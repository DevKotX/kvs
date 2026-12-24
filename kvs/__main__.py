# Copyright (c) 2026 DevKotX
"""Libraries"""
import sys
import pkgutil
import argparse
import importlib
# kvs module
from kvs import commands, __version__, __author__
from kvs.modules.console import Console

"""Main Code"""
class Main:
    def __init__(self):
        self.parser = argparse.ArgumentParser(description="KvSide Command Line Interface", add_help=False)
        self.parser.add_argument("-h", "--help", action="store_true")
        self.parser.add_argument("-V", "--version", action="store_true")   
        self.subparsers = self.parser.add_subparsers(title="Commands", dest="command")
        self.parser.error = self.show_error
        self.__link_commands()
    def run(self):
        try:
            args = self.parser.parse_args()
            if args.version: return self.show_version()
            if args.help or not args.command: return self.show_help()
            return args.handler(args)
        except KeyboardInterrupt: return 130
    def show_help(self):
        return importlib.import_module("kvs.commands.help").main()
    def show_error(self, message):
        Console.error(f"kvs: error: {message}")
        Console.error("Run 'kvs help' to see the available commands.", color=None)
        sys.exit(2)
    def show_version(self):
        Console.write(f"kvs {__version__}")
        Console.write(f"by {__author__}")
        return 0
    def __load_commands(self):
        loaded = {}
        for _, name, is_pkg in pkgutil.iter_modules(commands.__path__):
            if is_pkg or name.startswith("_"):
                continue
            module = importlib.import_module(f"kvs.commands.{name}")
            if hasattr(module, "main"):
                loaded[name.replace("_", "-")] = module
        return loaded

    def __link_commands(self):
        for name, module in self.__load_commands().items():
            parser = self.subparsers.add_parser(name)
            if hasattr(module, "link"):
                module.link(parser)
            parser.set_defaults(handler=module.main)

"""Run Code"""
def main():
    return Main().run()

if __name__ == "__main__":
    sys.exit(main())