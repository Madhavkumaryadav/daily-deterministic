# Reflection System Runtime

This folder contains the implementation runtime for the deterministic reflection tree.

## What it does
- Loads a static tree JSON file.
- Validates node integrity and deterministic transitions.
- Runs an interactive session in the terminal.

## Files
- run_reflection.py: Interactive deterministic session runner.
- validate_tree.py: Structural and deterministic validation checks.

## Usage
1. Validate tree:
   python system/validate_tree.py --tree planing/reflection-tree.json
2. Run session:
   python system/run_reflection.py --tree planing/reflection-tree.json

## Notes
- No AI is used at runtime.
- Decision nodes are resolved from routing_rules and recent answer signals.
- Signals are parsed from option text tags like [axis1:internal].
