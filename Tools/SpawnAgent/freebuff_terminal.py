"""Windows interactive Freebuff bridge; preserves login, ads, and consent UI."""
from pathlib import Path
import os
import shutil
import sys
import threading
import time

from agent_process import terminate_tree
from freebuff_model import set_model_preference


def load_pty():
    try:
        from winpty import PtyProcess
    except ImportError:
        runtime = Path(__file__).resolve().parent / 'provider-runtime/python'
        if runtime.is_dir():
            sys.path.insert(0, str(runtime))
        from winpty import PtyProcess
    return PtyProcess


def paste_assignment(process, prompt):
    """Bracketed paste keeps a multi-line assignment together until Enter."""
    if any(ord(char) < 32 and char not in '\r\n\t' for char in prompt):
        raise ValueError('Interactive prompts cannot contain terminal control characters')
    process.write('\x1b[200~' + prompt.replace('\r\n', '\n') + '\x1b[201~')
    time.sleep(0.15)
    process.write('\r')


def run_freebuff(command, prompt, cwd, timeout=None, model=None):
    if os.name != 'nt':
        print('The Freebuff terminal bridge currently supports Windows only.', file=sys.stderr)
        return 2
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        print('Freebuff needs an interactive PowerShell/Windows Terminal. '
              'Run this command there; --dry-run works without a terminal.', file=sys.stderr)
        return 2
    try:
        PtyProcess = load_pty()
    except ImportError:
        print('Install the Windows terminal dependency with: '
              f'"{sys.executable}" -m pip install pywinpty==3.0.3', file=sys.stderr)
        return 2
    import msvcrt
    print('Freebuff: sign in if needed.\n'
          'Press F2 when the empty chat input is ready to submit your assignment.\n'
          'Ctrl+C stops the session. Freebuff stays interactive after answering.', flush=True)
    process = None
    stopping = threading.Event()
    output_errors = []
    try:
        if model is not None:
            settings_path = set_model_preference(model)
            print(f'Requested model: {model}\nSaved in: {settings_path}\n'
                  'Confirm the model shown by Freebuff before pressing F2. '
                  'Freebuff controls account access and availability.', flush=True)
        columns, rows = shutil.get_terminal_size((120, 32))
        process = PtyProcess.spawn(command, cwd=str(cwd), env=os.environ.copy(),
                                   dimensions=(rows, columns))
        output_finished = threading.Event()

        def relay_output():
            try:
                while True:
                    text = process.read(8192)
                    if text:
                        sys.stdout.write(text)
                        sys.stdout.flush()
                    else:
                        time.sleep(0.02)
            except EOFError:
                pass
            except OSError as exc:
                if not stopping.is_set():
                    output_errors.append(exc)
            finally:
                output_finished.set()

        threading.Thread(target=relay_output, daemon=True).start()
        deadline = time.monotonic() + timeout if timeout else None
        submitted = False
        special_keys = {'H': '\x1b[A', 'P': '\x1b[B', 'M': '\x1b[C', 'K': '\x1b[D',
                        'G': '\x1b[H', 'O': '\x1b[F', 'S': '\x1b[3~',
                        'I': '\x1b[5~', 'Q': '\x1b[6~', 'R': '\x1b[2~', '\x0f': '\x1b[Z'}
        while process.isalive() and not output_finished.is_set():
            if deadline and time.monotonic() >= deadline:
                print('\nFreebuff timed out.', file=sys.stderr)
                return 124
            if not msvcrt.kbhit():
                time.sleep(0.02)
                continue
            key = msvcrt.getwch()
            if key == '\x03':
                return 130
            if key in ('\x00', '\xe0'):
                key = msvcrt.getwch()
                if key == '<':  # Windows F2 scan code. Never submit the assignment twice.
                    if not submitted:
                        paste_assignment(process, prompt)
                        submitted = True
                    continue
                key = special_keys.get(key, '')
            process.write('\x7f' if key == '\b' else key)
        output_finished.wait(1)
        if output_errors:
            raise RuntimeError(f'Terminal output connection failed: {output_errors[0]}')
        return process.exitstatus if process.exitstatus is not None else 1
    except KeyboardInterrupt:
        return 130
    except (OSError, RuntimeError, ValueError) as exc:
        print(f'Freebuff terminal failed: {exc}', file=sys.stderr)
        return 1
    finally:
        stopping.set()
        if process is not None:
            if process.isalive():
                terminate_tree(process.pid)
            process.close(force=True)
        sys.stdout.write('\x1b[0m\x1b[?25h\x1b[?1049l\x1b[?2004l\x1b[?1004l')
        sys.stdout.flush()
