# Copyright (c) 2026 DevKotX
"""Libraries"""
from kvs import __version__, __author__
from kvs.modules.console import Console

"""Functions"""
def main(args=None):
    Console.write(f"kvs {__version__}")
    Console.write(f"by {__author__}")
    return 0