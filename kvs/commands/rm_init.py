# Copyright (c) 2026 DevKotX
"""Libraries"""
from kvs.modules.console import Console
from kvs.modules.manifest import ProjectsList

"""Functions"""
def link(parser):
    parser.add_argument("id", type=int)

def main(args):
    ProjectsList.load()
    if not ProjectsList.rm(args.id):
        Console.error(f"kvs: no project with id {args.id}")
        return 1
    ProjectsList.save()
    Console.write("removed from the list (files were not deleted)")
    return 0