import argparse
import logging
import sys
from pathlib import Path
from string import ascii_lowercase
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from typing import Any, cast

from onlinejudge.dispatch import contest_from_url
from onlinejudge.type import Problem
from onlinejudge_prepare.main import chdir, get_config, get_directory
from onlinejudge_template.analyzer.combined import get_empty_analyzer_result
from onlinejudge_template.generator._main import run
from onlinejudge_template.types import AnalyzerResources

logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(prog="ojp")
    parser.add_argument("url")
    parser.add_argument("-v", "--verbose", action="store_true")
    parser.add_argument("-c", "--cookie")
    parser.add_argument("--config-file", type=Path)
    scheme, count_text = sys.argv[1:3]
    args = parser.parse_args(sys.argv[3:])
    count = int(count_text)
    if count < 1 or (scheme == "--lettered" and count > 26):
        parser.error(f"problem count out of range for {scheme}: {count}")
    ids = (
        ascii_lowercase[:count]
        if scheme == "--lettered"
        else map(str, range(1, count + 1))
    )

    contest = contest_from_url(args.url)
    if contest is None:
        parser.error(f"unrecognized contest URL: {args.url}")
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO)
    config = get_config(config_path=args.config_file)
    templates = config.get(
        "templates",
        {"main.cpp": "main.cpp", "naive.cpp": "main.cpp", "gen.py": "gen.py"},
    )
    # Use the same analyzer result and template renderer as oj-prepare on analysis failure.
    analyzed = get_empty_analyzer_result(
        AnalyzerResources(None, None, None, None, None)
    )
    for problem_id in ids:
        problem = SimpleNamespace(
            problem_id=problem_id,
            # Supported contest classes expose this attribute outside the base type.
            contest_id=cast(Any, contest).contest_id,
            get_service=contest.get_service,
        )
        # get_directory only reads the problem ID, contest ID, and service.
        directory = get_directory(
            problem=cast(Problem, problem), contest=contest, config=config
        )
        logger.info("prepare %s", directory)
        with chdir(directory):
            for filename, template in templates.items():
                path = Path(filename)
                if path.exists() or path.is_symlink():
                    continue
                code = run(analyzed, template_file=template)
                path.parent.mkdir(parents=True, exist_ok=True)
                with TemporaryDirectory(dir=path.parent) as temporary:
                    generated = Path(temporary) / path.name
                    generated.write_bytes(code)
                    if code.startswith(b"#!"):
                        generated.chmod(generated.stat().st_mode | 0o100)
                    try:
                        path.hardlink_to(generated)
                    except FileExistsError:
                        pass  # Another ojp already wrote this file.


if __name__ == "__main__":
    main()
