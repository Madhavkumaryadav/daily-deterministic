import argparse
import json
import re
import sys
from typing import Dict, List, Optional

SIGNAL_PATTERN = re.compile(r"\[([a-zA-Z0-9_]+:[a-zA-Z0-9_]+)\]")
RULE_PATTERN = re.compile(
    r"If both selected options include \[(?P<signal>[a-zA-Z0-9_]+:[a-zA-Z0-9_]+)\], "
    r"route to (?P<if_target>[a-zA-Z0-9_\-]+)\. Otherwise route to (?P<else_target>[a-zA-Z0-9_\-]+)\.",
    re.IGNORECASE,
)


class EngineError(Exception):
    pass


def load_tree(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def build_index(nodes: List[dict]) -> Dict[str, dict]:
    idx: Dict[str, dict] = {}
    for n in nodes:
        nid = n.get("id")
        if not nid:
            raise EngineError("Found node without id")
        if nid in idx:
            raise EngineError(f"Duplicate node id: {nid}")
        idx[nid] = n
    return idx


def extract_signals(option_text: str) -> List[str]:
    return SIGNAL_PATTERN.findall(option_text or "")


def prompt_choice(options: List[dict]) -> int:
    for i, opt in enumerate(options, 1):
        print(f"{i}. {opt['text']}")

    while True:
        raw = input("Select option number: ").strip()
        if not raw.isdigit():
            print("Please enter a number.")
            continue
        choice = int(raw)
        if 1 <= choice <= len(options):
            return choice - 1
        print("Choice out of range.")


def resolve_decision(node: dict, state: dict) -> str:
    rules = node.get("routing_rules", "")
    match = RULE_PATTERN.search(rules)
    if not match:
        raise EngineError(f"Unsupported routing_rules format in {node['id']}")

    signal = match.group("signal")
    if_target = match.group("if_target")
    else_target = match.group("else_target")

    last_two_answers = state["answers"][-2:]
    if len(last_two_answers) < 2:
        return else_target

    both_have_signal = all(signal in ans.get("signals", []) for ans in last_two_answers)
    return if_target if both_have_signal else else_target


def run(tree: dict) -> None:
    idx = build_index(tree["nodes"])
    current_id = tree["start_node_id"]

    state = {
        "signals": [],
        "answers": [],
    }

    while True:
        node = idx.get(current_id)
        if not node:
            raise EngineError(f"Unknown node id: {current_id}")

        ntype = node.get("type")
        print("\n" + "=" * 70)
        print(f"{node['id']} [{ntype}]")
        print(node.get("text", ""))

        if ntype == "end":
            print("\nSession complete.")
            break

        if ntype == "decision":
            target = resolve_decision(node, state)
            print(f"Decision resolved to: {target}")
            current_id = target
            continue

        options = node.get("options", [])
        if not options:
            raise EngineError(f"Node has no options: {node['id']}")

        selected_idx = prompt_choice(options)
        selected = options[selected_idx]

        answer_signals = extract_signals(selected.get("text", ""))
        state["signals"].extend(answer_signals)
        state["answers"].append(
            {
                "node_id": node["id"],
                "option_text": selected.get("text", ""),
                "signals": answer_signals,
            }
        )

        current_id = selected["target_node_id"]

    print("\nCaptured signals:")
    if state["signals"]:
        for s in state["signals"]:
            print(f"- {s}")
    else:
        print("- (none)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run deterministic reflection tree")
    parser.add_argument("--tree", required=True, help="Path to reflection-tree.json")
    args = parser.parse_args()

    try:
        tree = load_tree(args.tree)
        run(tree)
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERROR: failed to read tree file: {e}")
        return 1
    except (EngineError, KeyError) as e:
        print(f"ERROR: engine failure: {e}")
        return 1
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
