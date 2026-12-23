import pytest

from kvs import __version__


@pytest.mark.parametrize("args", [(), ("help",), ("-h",), ("--help",)])
def test_help(kvs, args):
    result = kvs(*args)
    assert result.returncode == 0, result.stderr
    assert result.stdout


@pytest.mark.parametrize("arg", ["version", "-V", "--version"])
def test_version(kvs, arg):
    result = kvs(arg)
    assert result.returncode == 0, result.stderr
    assert __version__ in result.stdout


def test_unknown_command(kvs):
    result = kvs("unknown-command")
    assert result.returncode == 2
    assert result.stderr


def test_first_run_creates_config(kvs, tmp_path):
    kvs("--version")
    assert (tmp_path / ".kvs" / "config.ini").is_file()