"""Runs one attempt, or every attempt when no path is given.

    python run.py java/strings/extend_vowels
    python run.py python/graphs/path_exists
    python run.py
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(source, capture):
    """Runs the judge of one attempt file. Returns the finished process, or the failed compilation."""
    if source.suffix == ".java":
        # ponytail: one javac per attempt, about a second each. Compile all attempts in one call if the overview gets slow.
        compiled = subprocess.run(
            ["javac", "-encoding", "UTF-8", "-d", "out", "-sourcepath", "java", str(source)],
            cwd=ROOT, capture_output=capture, text=True, errors="replace")
        if compiled.returncode != 0:
            return compiled
        package = ".".join(source.parent.relative_to(ROOT / "java").parts)
        command = ["java", "-cp", "out", f"{package}.{source.stem}"]
    else:
        command = [sys.executable, str(source)]
    return subprocess.run(command, cwd=ROOT, capture_output=capture, text=True, errors="replace")


def attempt_file(argument):
    path = (Path.cwd() / argument).resolve()
    if path.is_dir():
        path = path / ("Solution.java" if path.relative_to(ROOT).parts[0] == "java" else "solution.py")
    if not path.is_file():
        sys.exit(f"No attempt at {argument}. Expected java/<type>/<problem> or python/<type>/<problem>.")
    return path


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(run(attempt_file(sys.argv[1]), capture=False).returncode)
    for source in sorted(ROOT.glob("java/*/*/Solution.java")) + sorted(ROOT.glob("python/*/*/solution.py")):
        finished = run(source, capture=True)
        output = finished.stdout.strip() or finished.stderr.strip() or "no output"
        print(f"{source.parent.relative_to(ROOT).as_posix():<52} {output.splitlines()[-1]}")
