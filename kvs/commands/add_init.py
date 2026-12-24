# Copyright (c) 2026 DevKotX
"""Libraries"""
from pathlib import Path
from kvs.modules.console import Console
from kvs.modules.manifest import ProjectsList

"""Functions"""
def link(parser):
    parser.add_argument("path", nargs="?", default=".", help="project folder")
    parser.add_argument("--name", help="default: folder name")
    parser.add_argument("--type", choices=["krb", "klb"])

def main(args):
    path = Path(args.path).resolve()
    if not path.is_dir():
        Console.error(f"kvs: folder not found: {path}")
        return 1
    ProjectsList.load()
    if any(row["path"] == str(path) for row in ProjectsList.data):
        Console.error(f"kvs: project already added: {path}")
        return 1
    new_id = ProjectsList.add(args.name or path.name, args.type, path)
    ProjectsList.save()
    Console.write(f"added project {new_id}")
    return 0