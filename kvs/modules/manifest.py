# Copyright (c) 2026 DevKotX
"""Libraries"""
import re, csv
from pathlib import Path
from kvs.modules.config import Config
from kvs.modules.filesvar import projects_file

"""Classes"""
class ProjectsList:
    FIELDS = ["id", "name", "type", "path"]
    data = []
    
    @classmethod
    def load(cls):
        with projects_file.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file, skipinitialspace=True)
            cls.data = [{**row, "id": int(row["id"])} for row in reader]
    @classmethod
    def save(cls):
        with projects_file.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=cls.FIELDS)
            writer.writeheader()
            writer.writerows(cls.data)
    @classmethod
    def find(cls, id):
        return next((row for row in cls.data if row["id"] == id), None)
    @classmethod
    def add(cls, name, type, path):
        new_id = max((row["id"] for row in cls.data), default=0) + 1
        cls.data.append({"id": new_id, "name": name, "type": type, "path": str(path)})
        return new_id
    @classmethod
    def get(cls, id):
        row = cls.find(id)
        return row if row else {}
    @classmethod
    def rename(cls, id, name):
        row = cls.find(id)
        if row: row.update({"name": name})
        return bool(row)
    @classmethod
    def mv(cls, id, path):
        row = cls.find(id)
        if row: row.update({"path": path})
        return bool(row)
    @classmethod
    def rm(cls, id):
        row = cls.find(id)
        if row: cls.data.remove(row)
        return bool(row)
"""Temp"""
HEADS = {"krb": "RunBundle.ksm", "klb": "LibBundle.ksm"}

def find_project(start=None):
    """Return (root, type) of the project holding start, or (None, None)."""
    start = Path(start or Path.cwd()).resolve()
    for folder in (start, *start.parents):
        for kind, head in HEADS.items():
            if (folder / head).is_file():
                return folder, kind
    return None, None