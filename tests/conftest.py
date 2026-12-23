import os, sys
import pytest
import subprocess


@pytest.fixture
def kvs(tmp_path):
    """Run kvs with a temporary home, so your real ~/.kvs is never touched."""
    env = {**os.environ, "HOME": str(tmp_path), "USERPROFILE": str(tmp_path)}

    def run(*args):
        return subprocess.run(
            [sys.executable, "-m", "kvs", *args],
            capture_output=True, text=True, encoding="utf-8",
            env=env, cwd=tmp_path, timeout=30,
        )

    return run