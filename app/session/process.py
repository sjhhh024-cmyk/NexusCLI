import subprocess
from typing import List, Optional


class SessionProcess:
    def __init__(self, command: List[str], cwd: Optional[str] = None) -> None:
        self.command = command
        self.cwd = cwd
        self._proc: subprocess.Popen[str] | None = None

    def start(self) -> None:
        self._proc = subprocess.Popen(
            self.command,
            cwd=self.cwd,
            text=True,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            bufsize=1,
        )

    def send_line(self, line: str) -> str:
        if not self._proc or not self._proc.stdin or not self._proc.stdout:
            raise RuntimeError("process not started")
        self._proc.stdin.write(line + "\n")
        self._proc.stdin.flush()
        return self._proc.stdout.readline()

    def close(self) -> None:
        if self._proc:
            self._proc.terminate()
            self._proc.wait(timeout=5)
