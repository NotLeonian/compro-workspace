from contextlib import AbstractContextManager
from pathlib import Path
from typing import Any

from onlinejudge.type import Contest, Problem

def chdir(dir: Path) -> AbstractContextManager[None]: ...
def get_config(*, config_path: Path | None = ...) -> dict[str, Any]: ...
def get_directory(
    *, problem: Problem, contest: Contest | None, config: dict[str, Any]
) -> Path: ...
