#!/usr/bin/env python
"""Django command-line entry point for the learning project."""

import os
import sys

from django.core.management import execute_from_command_line


if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    sys.path.insert(0, os.path.dirname(__file__))
    execute_from_command_line(sys.argv)
