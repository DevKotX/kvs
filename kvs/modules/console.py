# Copyright (c) 2026 DevKotX
"""Libraries"""
import sys, time
import getpass as gp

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
    def error(cls, *texts, timeout=0, delay=0, color="red", end="\n"):
        cls.write(*texts, timeout=timeout, delay=delay, color=color, file=sys.stderr, end=end)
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