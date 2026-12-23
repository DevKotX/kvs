# Copyright (c) 2026 DevKotX
import shutil
from pathlib import Path

package_data = Path(__file__).resolve().parent.parent / "data"
user_root = Path.home() / ".kvs"

logger_folder = user_root / "logcat"
bundles_folder = user_root / "bundles"
packages_folder = user_root / "packages"

pkg_bin_folder = package_data / "bin"
pkg_data_folder = package_data / "data"
pkg_share_folder = package_data / "share"
pkg_source_folder = package_data / "source"

config_file = user_root / "config.ini"
devices_file = user_root / "devices.csv"
projects_file = user_root / "projects.csv"
tasks_file = user_root / "public_tasks.ksm"

# انسخ الناقص فقط
user_root.mkdir(parents=True, exist_ok=True)
for file in (config_file, devices_file, projects_file, tasks_file):
    if not file.exists():
        shutil.copy(package_data / file.name, file)

for kind in ("krb", "klb"):
    target = bundles_folder / kind
    target.mkdir(parents=True, exist_ok=True)
    for item in (package_data / "bundles" / kind).iterdir():
        dest = target / item.name
        if not dest.exists():
            if item.is_dir():
                shutil.copytree(item, dest)
            else:
                shutil.copy(item, dest)
