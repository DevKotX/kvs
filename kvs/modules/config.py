# Copyright (c) 2026 DevKotX
"""Libraries"""
from pathlib import Path
from configparser import ConfigParser
from kvs.modules.filesvar import config_file, devices_file, projects_file

"""Classes"""
class Config:
    data = ConfigParser(interpolation=None)
    @classmethod
    def load(cls):
        cls.data.read(str(config_file), encoding="UTF-8")
    @classmethod
    def save(cls):
        with config_file.open("w") as file:
            cls.data.write(file)
    @classmethod
    def set(cls, section, key, value):
        cls.data.set(section, key, value)
    @classmethod
    def get(cls, section, key, default=None):
        return cls.data.get(section, key, fallback=default)

class CsvList:
    pass
