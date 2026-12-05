"""pyclishot: turn real terminal output into a PNG screenshot of a terminal window."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("pyclishot")
except PackageNotFoundError:  # run from a source tree that is not installed
    __version__ = "0+unknown"
