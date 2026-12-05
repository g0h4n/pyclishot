import pytest


@pytest.fixture(autouse=True)
def commands_are_run_by_sh(monkeypatch):
    """The commands of the tests are written for sh, whatever the shell of the person who runs them."""
    monkeypatch.setenv("SHELL", "/bin/sh")
