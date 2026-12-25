# Copyright (c) 2026 DevKotX
"""Libraries"""
import time
# Rich Modules
from rich.console import Console as RichConsole
from rich.markup import escape
from rich.table import Table

"""Main Class"""
class Console:
    out = RichConsole(highlight=False)
    err = RichConsole(stderr=True, highlight=False)
    
    @classmethod
    def write(cls, *texts, timeout=0, delay=0, color=None, markdown=False, end="\n"):
        time.sleep(timeout)
        for text in texts:
            for char in str(text):
                cls.out.print(char, end="", style=color, markup=markdown, soft_wrap=True)
                time.sleep(delay)
        cls.out.print(end=end)
    
    @classmethod
    def warn(cls, text):
        cls.err.print(f"Warning: {text}", style="yellow", markup=False, soft_wrap=True)
    
    @classmethod
    def error(cls, text):
        cls.err.print(text, style="red", markup=False, soft_wrap=True)
    
    @classmethod
    def table(cls, rows, title=None):
        if not rows: return
            
        headers = list(dict.fromkeys(key for row in rows for key in row))
        table = Table(title=title)
        
        for header in headers:
            table.add_column(str(header), overflow="fold")
        for row in rows:
            values = (row.get(h) for h in headers)
            table.add_row(*("-" if v in (None, "") else escape(str(v)) for v in values))
        cls.out.print(table)
    
    @classmethod
    def enter(cls, text, timeout=0, delay=0, color=None, markdown=False, passwd=False):
        cls.write(text, timeout=timeout, delay=delay, color=color, end="")
        return cls.out.input(password=passwd)