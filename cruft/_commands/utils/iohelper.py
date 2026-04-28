import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from time import sleep
from typing import Optional


class AltTemporaryDirectory:
    def __init__(self, directory: Optional[str] = None):
        self.tmpdir = TemporaryDirectory()
        self._extended_path = False
        self._directory = directory or ""
        name = str(Path(self.tmpdir.name) / self._directory)
        if name not in sys.path:
            self._extended_path = True
            sys.path.append(name)

    def __enter__(self):
        return self.tmpdir.name

    def cleanup(self, cnt=0):
        pass

    def __exit__(self, exc, value, tb):
        self.cleanup()
