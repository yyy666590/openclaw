import json
from typing import List

from skills.self_improve.skill import execute

def load_tasks(path: str = "tasks/backlog.json") -> List[str]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def run_agent(model):
    tasks = load_tasks()
    for task in tasks:
        print("\nRunning task:", task)
        result = execute(task, model)
        print("\nImproved result:\n")
        print(result)
