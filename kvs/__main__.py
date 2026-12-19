# Copyright (c) 2026 DevKotX
"""Libraries"""
import sys
import pkgutil
import argparse
import importlib
# kvs module
from kvs import commands

"""Main Code"""
class Main:
    def __init__(self):
        self.parser = argparse.ArgumentParser(description="KvSide Command Line Interface")
        self.subparsers = self.parser.add_subparsers(title="Commands", dest="command")
        self.parser.error = self.show_error
        self.__link_commands()
    def run(self):
        args = self.parser.parse_args()
        print(args, args.command, sep="\n")
        try:
            if not args.command:
                print(True)
                return 1
            return args.handler(args)
        except KeyboardInterrupt: return 130
    def show_help(self):
        pass
    def show_error(self, message):
        pass
    def show_version(self):
        pass
    def __load_commands(self):
        commands = self.__load_commands()
        for command_name, command_module in commands.items():
            parser = self.subparsers.add_parser(command_name)
            if hasattr(command_module, "link"):
                command_module.link(parser)
            parser.set_defaults(handler=command_module.main)
    def __link_commands(self):
        loaded_commands = {}
        for _, module_name, is_pkg in pkgutil.iter_modules(commands.__path__):
            if is_pkg or module_name.startswith("_"):
                continue
            module = importlib.import_module(f"kvs.commands.{module_name}")
            if hasattr(module, "main"): loaded_commands[module_name.replace("_", "-")] = module
        return loaded_commands

"""Run Code"""
if __name__ == "__main__":
    sys.exit(Main().run())