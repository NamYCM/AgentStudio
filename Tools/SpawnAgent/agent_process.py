"""Terminate provider process trees on Windows and process groups on POSIX."""
import os
from pathlib import Path
import signal
import subprocess


def terminate_tree(pid):
    if os.name == 'nt':
        taskkill = Path(os.environ.get('SystemRoot', 'C:/Windows')) / 'System32/taskkill.exe'
        subprocess.run([str(taskkill), '/PID', str(pid), '/T', '/F'],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    else:
        try:
            os.killpg(pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
