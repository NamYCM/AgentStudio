"""Launch Codex, Claude Code, or Freebuff with a self-contained assignment.

Codex/Claude run unattended. Freebuff uses a Windows interactive terminal:
sign in, select a model, then press F2 to submit the supplied assignment.
No provider inherits the controller chat. Local provider rules still apply.
See spawn-subagent.md beside this script for usage and provider options.
"""

import argparse
from contextlib import ExitStack
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from agent_process import terminate_tree

TOOLS = Path(__file__).resolve().parent
PROJECT = TOOLS.parents[2]
sys.path.insert(1, str(TOOLS.parent))

from studio_call_log import document_folder_from_argv, log_call


class _UsageError(SystemExit):
    def __init__(self, message):
        super().__init__(message)
        self.code = 2


class _ArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        print(f'{self.prog}: error: {message}', file=sys.stderr)
        raise _UsageError(message)


def find_executable(provider):
    """Find a CLI on PATH or in known native installation locations."""
    executable = shutil.which(provider)
    if executable:
        return executable
    home = Path.home()
    candidates = []
    if provider == 'codex' and sys.platform == 'win32':
        local = Path(os.environ.get('LOCALAPPDATA', home / 'AppData/Local'))
        candidates = list((local / 'OpenAI/Codex/bin').glob('*/codex.exe'))
        candidates.sort(key=lambda path: path.stat().st_mtime, reverse=True)
    elif provider == 'claude':
        candidates = [home / '.local/bin' / ('claude.exe' if os.name == 'nt' else 'claude')]
    elif provider == 'freebuff':
        name = 'freebuff.exe' if os.name == 'nt' else 'freebuff'
        candidates = [TOOLS / 'provider-runtime/freebuff' / name,
                      home / '.config/manicode' / name]
    return next((str(path) for path in candidates if path.is_file()), None)


def native_command(executable, provider):
    """Avoid cmd.exe interpretation of npm shims and provider arguments."""
    path = Path(executable)
    if os.name == 'nt' and path.suffix.lower() in ('.cmd', '.bat', '.ps1'):
        if provider == 'freebuff':
            native = Path.home() / '.config/manicode/freebuff.exe'
            if native.is_file():
                return [str(native)]
        raise ValueError('A shell wrapper was found. Use --executable with the native '
                         f'{provider} executable instead of a .cmd/.bat/.ps1 file.')
    return [str(path)]


def stop_worker(process):
    """Stop the child and its command tree on timeout or cancellation."""
    terminate_tree(process.pid)
    if process.poll() is None:
        process.kill()
    process.wait()


def run_headless(command, prompt, cwd, timeout):
    options = {'creationflags': subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == 'nt' else {
        'start_new_session': True}
    try:
        # A file avoids Windows' synchronous pipe write blocking before the
        # timeout starts when a CLI never reads a large assignment from stdin.
        with tempfile.TemporaryFile(dir=TOOLS) as task_input:
            task_input.write(prompt.encode('utf-8'))
            task_input.seek(0)
            process = subprocess.Popen(command, cwd=cwd, stdin=task_input, **options)
            try:
                return process.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                stop_worker(process)
                print(f'Worker exceeded {timeout} seconds and was stopped.', file=sys.stderr)
                return 124
            except KeyboardInterrupt:
                stop_worker(process)
                return 130
    except OSError as exc:
        print(f'Could not launch worker: {exc}', file=sys.stderr)
        return 1


def _positive_timeout(value):
    timeout = float(value)
    if not math.isfinite(timeout) or timeout <= 0:
        raise argparse.ArgumentTypeError('must be greater than zero')
    return timeout


def main(argv=None):
    parser = _ArgumentParser(description=__doc__)
    parser.add_argument('prompt', nargs='?', help='Self-contained assignment')
    parser.add_argument('--prompt-file', type=Path, help='Read assignment from a UTF-8 file')
    parser.add_argument('--document-folder-path', required=True, help='Resolved Studio document folder for call logs')
    parser.add_argument('--provider', choices=['codex', 'freebuff', 'claude'], default='codex')
    parser.add_argument('--mode', choices=['auto', 'headless', 'interactive'], default='auto')
    parser.add_argument('--cwd', type=Path, default=PROJECT, help='Worker directory (default: project)')
    parser.add_argument('--model', help='Optional provider model ID; omit to keep its current default')
    parser.add_argument('--sandbox', choices=['read-only', 'workspace-write'],
                        help='Codex only; default: read-only')
    parser.add_argument('--permission-mode', choices=['default', 'acceptEdits', 'plan', 'dontAsk'],
                        help='Claude only; uses Claude permissions, not a filesystem sandbox')
    parser.add_argument('--timeout', type=_positive_timeout, help='Seconds; default: 180 headless, unlimited Freebuff')
    parser.add_argument('--executable', help='Explicit path to the provider CLI executable')
    parser.add_argument('--dry-run', action='store_true', help='Print launch details without running')
    parser.add_argument('--check', action='store_true', help='Locate CLI and print its version without a task')
    argv = sys.argv[1:] if argv is None else list(argv)
    try:
        args = parser.parse_args(argv)
    except SystemExit as error:
        documents = document_folder_from_argv(argv)
        if error.code and documents:
            with log_call(documents, 'SpawnAgent', 'spawn_subagent', {'argv': argv}):
                raise
        raise

    with ExitStack() as stack:
        try:
            record = stack.enter_context(log_call(
                args.document_folder_path, 'SpawnAgent', 'spawn_subagent', vars(args), strict=True,
            ))
        except (OSError, ValueError) as error:
            parser.error(str(error))
        result = _run(parser, args)
        record(result)
        return result


def _run(parser, args):
    if args.sandbox and args.provider != 'codex':
        parser.error('--sandbox is Codex-only; it cannot constrain Freebuff or Claude')
    if args.permission_mode and args.provider != 'claude':
        parser.error('--permission-mode is Claude-only')
    mode = ('interactive' if args.provider == 'freebuff' else 'headless') if args.mode == 'auto' else args.mode
    if args.provider == 'freebuff':
        if mode != 'interactive':
            parser.error('Freebuff does not support headless mode; use --mode interactive')
        if args.model is not None:
            from freebuff_model import validate_model
            try:
                validate_model(args.model)
            except ValueError as exc:
                parser.error(str(exc))
    elif mode != 'headless':
        parser.error('This launcher supports interactive mode for Freebuff only')
    cwd = args.cwd.expanduser().resolve()
    if not cwd.is_dir():
        parser.error(f'Working directory does not exist: {cwd}')
    executable = args.executable or find_executable(args.provider)
    if not executable:
        parser.error(f'{args.provider} CLI not found. See AgentWorkspace/Tools/agent-launcher.md or pass --executable PATH.')
    executable = shutil.which(executable) or str(Path(executable).expanduser().resolve())
    if not Path(executable).is_file():
        parser.error(f'CLI executable does not exist: {executable}')
    try:
        command = native_command(executable, args.provider)
    except ValueError as exc:
        parser.error(str(exc))
    if args.check:
        print(f'{args.provider}: {executable}', flush=True)
        try:
            return subprocess.run(command + ['--version'], cwd=cwd, timeout=20,
                                  check=False).returncode
        except (OSError, subprocess.TimeoutExpired) as exc:
            print(f'CLI check failed: {exc}', file=sys.stderr)
            return 1
    if (args.prompt is None) == (args.prompt_file is None):
        parser.error('Supply exactly one prompt or --prompt-file')
    try:
        prompt = args.prompt_file.read_text(encoding='utf-8-sig') if args.prompt_file else args.prompt
    except (OSError, UnicodeError) as exc:
        parser.error(f'Could not read prompt file: {exc}')
    if not prompt.strip():
        parser.error('Assignment must not be empty')
    if args.provider == 'codex':
        command += ['exec', '--sandbox', args.sandbox or 'read-only', '--ephemeral',
                    '--skip-git-repo-check', '--color', 'never', '--json', '--cd', str(cwd)]
        if args.model:
            command += ['--model', args.model]
        command += ['-']
    elif args.provider == 'claude':
        command += ['--print', '--output-format', 'stream-json', '--verbose', '--no-session-persistence']
        if args.model:
            command += ['--model', args.model]
        if args.permission_mode:
            command += ['--permission-mode', args.permission_mode]
    if args.dry_run:
        print(json.dumps({'provider': args.provider, 'mode': mode, 'command': command,
                          'cwd': str(cwd), 'stdin': prompt if mode == 'headless' else None,
                          'interactive_prompt': prompt if mode == 'interactive' else None,
                          'requested_model': args.model},
                         ensure_ascii=True, indent=2))
        return 0
    print(f'Launching {args.provider} ({mode}) in {cwd}', file=sys.stderr, flush=True)
    if mode == 'interactive':
        from freebuff_terminal import run_freebuff
        return run_freebuff(command, prompt, cwd, args.timeout, model=args.model)
    return run_headless(command, prompt, cwd, args.timeout or 180)


if __name__ == '__main__':
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8', errors='replace')
    raise SystemExit(main())
