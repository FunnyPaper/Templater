import os.path
import subprocess
import sys


def test_cli_bin_runs():
    result = subprocess.run(
        ["poetry", "run", "templater", "-n", "LAM"],
        capture_output=True,
        text=True
    )
    assert "Hello LAM" in result.stdout

def test_cli_python_runs():
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    src_path = os.path.join(project_root, "src")

    env = os.environ.copy()
    env["PYTHONPATH"] = os.pathsep.join([src_path, env.get("PYTHONPATH", "")])

    result = subprocess.run(
        [sys.executable, "-m", "templater.cli", "-n", "LAM"],
        capture_output=True,
        text=True,
        env=env,
        cwd=project_root
    )
    assert "Hello LAM" in result.stdout