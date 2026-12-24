# Copyright (c) 2026 DevKotX
"""Libraries"""
import shutil
from pathlib import Path
from kvs.modules.console import Console
from kvs.modules.manifest import ProjectsList

"""Functions"""
def link(parser):
    parser.add_argument("id", type=int)
    parser.add_argument("path", help="new project folder (must not exist)")

def main(args):
    ProjectsList.load()
    project = ProjectsList.find(args.id)
    if project is None:
        Console.error(f"kvs: no project with id {args.id}")
        return 1
    source, target = Path(project["path"]), Path(args.path).resolve()
    if not source.is_dir() or target.exists() or source in target.parents:
        Console.error(f"kvs: cannot move {source} to {target}")
        return 1
    shutil.move(str(source), str(target))
    ProjectsList.mv(args.id, str(target))
    ProjectsList.save()
    return 0