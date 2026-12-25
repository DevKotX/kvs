# Copyright (c) 2026 DevKotX
"""Libraries"""
from kvs.modules.console import Console
from kvs.modules.manifest import ProjectsList, find_project

"""Functions"""
def link(parser):
    parser.add_argument("path", nargs="?", help="default: current folder")

def main(args):
    root, kind = find_project(args.path)
    if root is None:
        Console.error("kvs: no RunBundle.ksm or LibBundle.ksm found")
        return 1
    ProjectsList.load()
    row = next((r for r in ProjectsList.data if r["path"] == str(root)), None)
    Console.write(f"name: {row['name'] if row else root.name}")
    Console.write(f"type: {kind}")
    Console.write(f"path: {root}")
    Console.write(f"id:   {row['id'] if row else 'not added'}")
    return 0