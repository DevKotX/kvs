"""Libraries"""
from kvs import __version__
from kvs.modules.console import Console

"""Functions"""
def link(parser):
    pass

def main(args=None):
    Console.write(f"kvs {__version__}")
    return 0