# Copyright (c) 2026 DevKotX
"""Libraries"""
import re
import zipfile
from pathlib import Path
from kvs.modules.config import Config
from kvs.modules.console import Console
from kvs.modules.filesvar import bundles_folder
from kvs.modules.manifest import HEADS, ProjectsList

"""Functions"""
def link(parser):
    parser.add_argument("path", help="new project folder")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--krb", dest="type", action="store_const", const="krb", help="application (default)")
    group.add_argument("--klb", dest="type", action="store_const", const="klb", help="library")
    parser.set_defaults(type="krb")
    parser.add_argument("--bundle", default="none", help="template name")
    parser.add_argument("--package", help="package name")

def main(args):
    path = Path(args.path).resolve()
    name = path.name
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", name):
        Console.error(f"kvs: invalid project name: {name}")
        return 1
    if path.exists() and (not path.is_dir() or any(path.iterdir())):
        Console.error(f"kvs: folder is not empty: {path}")
        return 1
    template = bundles_folder / args.type / f"{args.bundle}.zip"
    if not template.is_file() and args.bundle != "none":
        Console.error(f"kvs: bundle not found: {args.type}/{args.bundle}")
        return 1

    Config.load()
    default = Config.get("bundle", "pkg_name", "com.example.{project_name}")
    package = args.package or default.replace("{project_name}", name)

    path.mkdir(parents=True, exist_ok=True)
    if template.is_file():
        with zipfile.ZipFile(template) as archive:
            archive.extractall(path)
        for file in path.rglob("*"):
            if file.is_file():
                data = file.read_bytes()
                file.write_bytes(data.replace(b"{PACKAGE_NAME}", package.encode()))
    else:  # no template yet: create empty project files
        for file in (HEADS[args.type], "kvs.mod", "kvs.env"):
            (path / file).touch()

    ProjectsList.load()
    new_id = ProjectsList.add(name, args.type, path)
    ProjectsList.save()
    Console.write(f"created project {new_id}: {path}", color="green")
    return 0