import json
from pathlib import Path


def test_solver_solves_recolor_task():
    nb = json.loads(Path("project-abstraction.ipynb").read_text(encoding="utf-8"))
    code = "".join(nb["cells"][1]["source"])
    # Load definitions without executing __main__ boilerplate
    ns = {"__name__": "test_module"}
    exec(compile(code, "project-abstraction.ipynb", "exec"), ns)

    task = {
        "train": [
            {
                "input": [[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 0, 0], [0, 0, 0, 0]],
                "output": [[0, 0, 0, 0], [0, 2, 2, 0], [0, 2, 0, 0], [0, 0, 0, 0]],
            }
        ],
        "test": [
            {
                "input": [[0, 3, 3, 0], [0, 3, 3, 0], [0, 0, 3, 0], [0, 0, 0, 0]],
            }
        ],
    }
    preds = ns["solve_task"](task)
    assert preds == [[[0, 2, 2, 0], [0, 2, 2, 0], [0, 0, 2, 0], [0, 0, 0, 0]]]
