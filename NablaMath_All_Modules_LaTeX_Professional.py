#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compatibility shim.

Legacy single-file entrypoint kept for backwards compatibility.
The implementation now lives inside the ``nablamath`` package.
"""

from nablamath.core import *  # noqa: F401,F403
from nablamath.cli import main


if __name__ == "__main__":
    main()
