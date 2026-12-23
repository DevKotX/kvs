# Copyright (c) 2026 DevKotX
from pathlib import Path

package_data = Path(__file__).resolve().parent.parent / "data"
user_root = Path.home() / ".kvs"

logger_folder = package_data / "logcat"
bundles_folder = package_data / "bundles"
packages_folder = package_data / "packages"

config_file = package_data / "config.ini"
devices_file = package_data / "devices.csv"
projects_file = package_data / "projects.csv"
tasks_file = package_data / "public_tasks.ksm"
