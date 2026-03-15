from typing import Any

from .reflection_engine import load_reflections, save_reflection


def execute(task: str, model: Any):
    reflections = load_reflections()
    previous_lessons = "\n".join(
        r.get("lesson", "") for r in reflections[-10:] if r.get("lesson")
    )

    solve_prompt = f"""
Task: {task}
Previous lessons learned:
{previous_lessons}

Solve the task using the lessons above.
"""
    first_result = model.generate(solve_prompt)

    critique_prompt = f"""
Evaluate the following solution and describe mistakes or weaknesses.
Task: {task}
Solution: {first_result}
Provide a short reflection and lesson.
"""
    reflection = model.generate(critique_prompt)

    improve_prompt = f"""
Task: {task}
Original solution: {first_result}
Reflection: {reflection}
Produce a better solution that applies the reflection.
"""
    improved_result = model.generate(improve_prompt)

    save_reflection({
        "task": task,
        "lesson": reflection,
    })

    return improved_result
