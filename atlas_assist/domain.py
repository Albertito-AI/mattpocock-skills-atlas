"""Check a proposed skill graph against AGENTS.md and .agents/invocation.md."""

from collections import Counter
from graphlib import CycleError, TopologicalSorter

DESCRIPTION = (
    "Review skill invocation settings and direct calls across Claude Code and "
    "Codex. Supply complete records, omitting flags absent in the files. "
    "List operative calls only, excluding mentions and human recommendations."
)
NAME = {"type": "string", "minLength": 1, "maxLength": 80}
SCHEMA = {
    "type": "object", "required": ["skills"], "additionalProperties": False,
    "properties": {"skills": {
        "type": "array", "minItems": 1, "maxItems": 64,
        "items": {
            "type": "object", "required": ["name", "calls"], "additionalProperties": False,
            "properties": {
                "name": NAME,
                "disable-model-invocation": {"type": "boolean"},
                "allow_implicit_invocation": {"type": "boolean"},
                "calls": {"type": "array", "maxItems": 12, "items": NAME},
            },
        },
    }},
}
EXAMPLE = {"skills": [
    {"name": "draft", "calls": ["publish"]},
    {"name": "publish", "disable-model-invocation": True,
     "allow_implicit_invocation": False, "calls": []},
]}


def analyse(data: dict) -> dict:
    rows = data["skills"]
    counts = Counter(row["name"] for row in rows)
    modes = {}
    for row in rows:
        name = row["name"]
        disabled = row.get("disable-model-invocation", False)
        allowed = row.get("allow_implicit_invocation", True)
        if not name.strip() or counts[name] > 1:
            modes[name] = "ambiguous_name"
        elif disabled == allowed:
            modes[name] = "inconsistent_flags"
        else:
            modes[name] = "human_only" if disabled else "model_callable"

    graph = {}
    issues = []
    for index, row in enumerate(rows, 1):
        name = row["name"]
        if modes[name] in {"ambiguous_name", "inconsistent_flags"}:
            issues.append({"skill_number": index, "reason": modes[name]})
            continue
        graph[name] = []
        for position, target in enumerate(row["calls"], 1):
            mode = modes.get(target, "outside_inventory")
            if mode == "model_callable":
                graph[name].append(target)
            else:
                issues.append({"skill_number": index, "call_number": position, "reason": mode})

    cycle = []
    try:
        TopologicalSorter(graph).prepare()
    except CycleError as error:
        cycle = error.args[1]
    return {
        "modes": modes, "issues": issues, "one_possible_cycle": cycle,
        "review": "Use one-based positions. Align flags, clarify unknown calls and leave "
                  "human-only choices to the user. Inspect any cycle for a stopping condition.",
    }
