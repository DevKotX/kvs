# Copyright (c) 2026 DevKotX
"""Libraries"""
import csv, zipfile
from pathlib import Path
from kvs.modules.config import Config
from kvs.modules.filevar import projects_file

"""Classes"""
class ProjectsList:
    data = []
    @classmethod
    def load(cls):
        with projects_file.open("a") as file:
            cls.data = csv.DictReader(file)
    @classmethod
    def save(cls):
        with projects_file.open("w") as file:
            fieldnames = ["id", "name", "type", "path"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(cls.data)
    @classmethod
    def add(cls, name, type, path):
        cls.data.append({"id": len(cls.data) + 1, "name": name, "type": type, "path": path})
    @classmethod
    def rename(cls, id, name):
        try:
            if not id <= 0 and cls.data[id - 1]["id"] == id:
                cls.data[id - 1]["name"] = name
        except IndexError: pass
    @classmethod
    def move(cls, id, path):
        try:
            if not id <= 0 and cls.data[id - 1]["id"] == id:
                cls.data[id - 1]["path"] = path
        except IndexError: pass
    @classmethod
    def rm(cls, id):
        try:
            if not id <= 0 and cls.data[id - 1]["id"] == id:
                del cls.data[id - 1]
        except IndexError: pass
