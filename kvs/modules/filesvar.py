# Copyright (c) 2026 DevKotX
"""Libraries"""
from pathlib import Path

"""Variables"""
root = Path.cwd() / "data"

logger_folder = root / "logcat"
bundles_folder = root / "bundles"
packages_folder = root / "packages"

config_file = root / "config.ini"
devices_file = root / "devices.csv"
projects_file = root / "projects.csv"
tasks_file = root / "public_tasks.ksm"