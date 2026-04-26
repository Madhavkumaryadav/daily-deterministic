# daily-deterministic

Deterministic end-of-day reflection system for employee self-review.

## What is in this repo

- `planing/` contains the process documentation and the static reflection tree JSON.
- `system/` contains the runnable deterministic engine and validator.

## How it works

The reflection flow is fully static and signal-based:

- Questions collect one signal per option.
- Decision nodes read the most recent signals and route to exactly one next node.
- Reflection nodes provide the tailored prompt for the chosen lean.
- Bridge nodes move the user from one axis to the next.
- Summary and end nodes close the session.

## Run the system

From the project root:

```powershell
python .\system\validate_tree.py --tree .\planing\reflection-tree.json
python .\system\run_reflection.py --tree .\planing\reflection-tree.json
```

If `python` is not available on your Windows machine, use:

```powershell
py .\system\validate_tree.py --tree .\planing\reflection-tree.json
py .\system\run_reflection.py --tree .\planing\reflection-tree.json
```

## Files to know

- [planing/README.md](planing/README.md)
- [planing/process-definition.md](planing/process-definition.md)
- [planing/why-this-process.md](planing/why-this-process.md)
- [planing/how-it-works.md](planing/how-it-works.md)
- [planing/example-axis1-flow.md](planing/example-axis1-flow.md)
- [planing/reflection-tree.json](planing/reflection-tree.json)
- [system/README.md](system/README.md)
- [system/validate_tree.py](system/validate_tree.py)
- [system/run_reflection.py](system/run_reflection.py)

## Notes

- No AI is used at runtime.
- The tree is deterministic and validated before execution.
- The interactive runner works in a terminal session on Windows.
