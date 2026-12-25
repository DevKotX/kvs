"""Libraries"""
from kvs.modules.config import Config
from kvs.modules.console import Console
from kvs.modules.manifest import ProjectsList

"""Functions"""
def link(parser):
    pass

def main(args=None):
    Config.load()
    ProjectsList.load()

    project_id = Config.get("bundle", "last_project")
    if project_id: last_project = ProjectsList.get(project_id)

    Console.write("------------Projects List------------", color="cyan")
    Console.write("")
    if project_id:
        Console.write("Last Project:", color="green")
        Console.write(f"    - id:   {last_project['id']}")
        Console.write(f"    - name: {last_project['name']}")
        Console.write(f"    - type: {last_project['type']}")
        Console.write(f"    - path: {last_project['path']}")
        Console.write("")
    if ProjectsList.data:
        projects = list(ProjectsList.data)
        Console.table(projects, title="Projects")
    else:
        Console.warn("kvs: There are no projects to display.")
    return 0
