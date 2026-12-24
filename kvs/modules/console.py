# Copyright (c) 2026 DevKotX
"""Libraries"""
import sys, time
import getpass as gp
import warnings as warn

"""Main Class"""
class Console:
    __COLORS = {
        "red": "\033[31m",
        "blue": "\033[34m",
        "cyan": "\033[36m",
        "green": "\033[32m",
        "yellow": "\033[33m",
        "black": "\033[30m",
        "white": "\033[37m"
    }
    __RESET = "\033[0m"
    @classmethod
    def write(cls, *texts, timeout=0, delay=0, color=None, file=sys.stdout, end="\n"):
        time.sleep(timeout)
        for text in texts:
            for char in str(text):
                file.write(cls.colorize(char, color))
                file.flush()
                time.sleep(delay)
        sys.stdout.write(end)
    @classmethod
    def warn(cls, text):
        warn.showwarning = cls.plain_warning
        warn.warn(cls.colorize(text, "yellow"))
    @classmethod
    def error(cls, text):
        cls.write(text, color="red", file=sys.stderr)
    @classmethod
    def table(cls, tbl):
        if not tbl: return
        headers = list(dict.fromkeys(key for row in tbl for key in row.keys()))

        widths = []
        for h in headers:
            values = [str(row.get(h) or "-") for row in tbl]
            widths.append(max(len(str(h)), *(len(v) for v in values)) + 2)

        def format_row(values):
            return "| " + " | ".join(f"{val:<{w}}" for val, w in zip(values, widths)) + " |"

        separator = "+" + "+".join("-" * (w + 2) for w in widths) + "+"

        cls.write(separator)
        cls.write(format_row(headers))
        cls.write(separator)

        for row in tbl:
            values = [str(row.get(h) or fillvalue) for h in headers]
            cls.write(format_row(row))
        cls.write(separator)
    @classmethod
    def enter(cls, text, timeout=0, delay=0, color=None, passwd=False):
        cls.write(text, timeout=timeout, delay=delay, color=color, end="")
        if passwd: result = gp.getpass("")
        else: result = input()
        return result
    @classmethod
    def colorize(cls, text, color):
        if color in cls.__COLORS:
            return f"{cls.__COLORS[color]}{text}{cls.__RESET}"
        return text
    @staticmethod
    def plain_warning(message, category, filename, lineno, file=None, line=None):
        target = file if file is not None else __import__("sys").stderr
        target.write(f"Warning: {message}\n")