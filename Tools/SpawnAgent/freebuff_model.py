"""Set Freebuff's saved model preference using its settings.json schema.

No model means no settings access. Explicit picks persist, just like /model.
Canonical IDs use freebuffModel; server catalog keys use freebuffModelKey.
"""
import json
import os
from pathlib import Path
import re
import stat
import tempfile


def reject_non_json_constant(value):
    raise ValueError(f'Non-JSON numeric constant: {value}')


def validate_model(model):
    if re.fullmatch(r'[a-z0-9][a-z0-9_.-]*/[a-z0-9][a-z0-9_.:-]*', model):
        return 'freebuffModel'
    if re.fullmatch(r'[a-z0-9][a-z0-9-]{1,63}', model):
        return 'freebuffModelKey'
    raise ValueError('Freebuff --model requires a canonical ID such as '
                     'openai/gpt-6.1-sol, or an exact server catalog key. '
                     'Display names with spaces are not model IDs.')


def config_directory():
    override = os.environ.get('FREEBUFF_CONFIG_DIR')
    if override:
        directory = Path(override)
        if not directory.is_absolute():
            raise ValueError('FREEBUFF_CONFIG_DIR must be an absolute path')
        return directory
    environment = os.environ.get('NEXT_PUBLIC_CB_ENVIRONMENT', 'prod')
    if not re.fullmatch(r'[a-zA-Z0-9_-]+', environment):
        raise ValueError('Invalid NEXT_PUBLIC_CB_ENVIRONMENT')
    name = 'manicode' if environment == 'prod' else f'manicode-{environment}'
    return Path.home() / '.config' / name


def set_model_preference(model, config_dir=None):
    if model is None:
        return None
    field = validate_model(model)
    directory = Path(config_dir) if config_dir is not None else config_directory()
    settings_path = directory / 'settings.json'
    original = settings_path.read_bytes() if settings_path.exists() else None
    try:
        settings = json.loads(original.decode('utf-8-sig'),
                              parse_constant=reject_non_json_constant) if original is not None else {}
    except (UnicodeError, ValueError) as exc:
        raise ValueError(f'Cannot update invalid Freebuff settings: {settings_path}') from exc
    if not isinstance(settings, dict):
        raise ValueError(f'Freebuff settings must be a JSON object: {settings_path}')
    settings[field] = model
    if field == 'freebuffModel':
        # The catalog pick otherwise wins over the newly requested compiled ID.
        settings.pop('freebuffModelKey', None)
    directory.mkdir(parents=True, exist_ok=True)
    mode = stat.S_IMODE(settings_path.stat().st_mode) if original is not None else 0o600
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=directory,
                                         prefix='.launcher-model-', suffix='.tmp',
                                         delete=False) as stream:
            temporary = Path(stream.name)
            json.dump(settings, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temporary, mode)
        current = settings_path.read_bytes() if settings_path.exists() else None
        if current != original:
            raise OSError('Freebuff settings changed during model selection; retry the launch')
        os.replace(temporary, settings_path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return settings_path
