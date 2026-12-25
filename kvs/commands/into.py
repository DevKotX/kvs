# Copyright (c) 2026 DevKotX
"""Libraries"""
import os
import subprocess
from kvs.modules.console import Console
from kvs.modules.manifest import find_project

"""Functions"""
def link(parser):
    parser.add_argument("path", nargs="?", help="default: current folder")

def main(args):
    root, _ = find_project(args.path)
    if root is None:
        Console.error("kvs: no RunBundle.ksm or LibBundle.ksm found")
        return 1
    if os.name == "nt":
        shell = os.environ.get("COMSPEC", "cmd.exe")
    else:
        shell = os.environ.get("SHELL", "/bin/sh")
    Console.write(f"entering {root.name}, type 'exit' to leave")
    env = {**os.environ, "KVS_PROJECT": str(root)}
    return subprocess.call([shell], cwd=root, env=env)