# Copyright (c) 2026 DevKotX
"""Libraries"""
from datetime import datetime
from kvs.modules.config import Config
from kvs.modules.filesvar import logger_folder

"""Main Class"""
class Logger:
    __LEVELS = {"debug": 10, "info": 20, "warn": 30, "error": 40}
    __file = None

    @classmethod
    def log(cls, level, message):
        Config.load()
        minimum = Config.get("logger", "log_level", "info").lower()
        if cls.__LEVELS[level] < cls.__LEVELS.get(minimum, 20):
            return
        now = datetime.now()
        values = {
            "date": now.strftime(Config.get("logger", "date_format", "%Y-%m-%d")),
            "time": now.strftime(Config.get("logger", "time_format", "%H-%M-%S")),
            "level": level.upper(),
            "message": message,
        }
        line = Config.get("logger", "log_mess_format", "[{date} | {time}] [{level}] {message}")
        try:
            if cls.__file is None:  # ملف واحد لكل تشغيل
                name = Config.get("logger", "log_file_format", "{date}_{time}_{level}")
                logger_folder.mkdir(parents=True, exist_ok=True)
                cls.__file = logger_folder / (name.format(**values) + ".log")
            with cls.__file.open("a", encoding="utf-8") as file:
                file.write(line.format(**values) + "\n")
        except OSError:
            pass  # فشل السجل لا يجب أن يوقف kvs

    @classmethod
    def debug(cls, message): cls.log("debug", message)
    @classmethod
    def info(cls, message): cls.log("info", message)
    @classmethod
    def warning(cls, message): cls.log("warning", message)
    @classmethod
    def error(cls, message): cls.log("error", message)