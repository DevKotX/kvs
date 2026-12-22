# Copyright (c) 2026 DevKotX
import shutil
from pathlib import Path

package_data = Path(__file__).resolve().parent.parent / "data"
root = Path.home() / ".kvs"

logger_folder = root / "logcat"
bundles_folder = package_data / "bundles"
packages_folder = root / "packages"

config_file = root / "config.ini"
devices_file = root / "devices.csv"
projects_file = root / "projects.csv"
tasks_file = root / "public_tasks.ksm"

# أول تشغيل: انسخ الملفات الافتراضية
root.mkdir(parents=True, exist_ok=True)
for file in (config_file, devices_file, projects_file, tasks_file):
    if not file.exists():
        shutil.copy(package_data / file.name, file)