import json
import os

MEMORY_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "memory", "reflections.json")
)

def load_reflections():
    if not os.path.exists(MEMORY_PATH):
        return []
    try:
        with open(MEMORY_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_reflection(reflection):
    reflections = load_reflections()
    reflections.append(reflection)
    with open(MEMORY_PATH, "w", encoding="utf-8") as f:
        json.dump(reflections, f, indent=2, ensure_ascii=False)
