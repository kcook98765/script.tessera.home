"""Explicit Program add-on / RunScript entry point for Tessera Hub."""

import sys

from resources.lib.launcher import launch

if __name__ == '__main__' and not sys.argv[1:]:
    launch()
