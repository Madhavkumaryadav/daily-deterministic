import argparse
import json
import re
import sys
from typing import Dict, List, Tuple

ALLOWED_TYPES = {"start", "question", "decision", "reflection", "bridge", "summary", "end"}
SIGNAL_PATTERN = re.compile(r"\[([a-zA-Z0-9_]+:[a-zA-Z0-9_]+)\]")
RULE_PATTERN = re.compile(
    r"If both selected options include \[(?P<signal>[a-zA-Z0-9_]+:[a-zA-Z0-9_]+)\], "
    r"route to (?P<if_target>[a-zA-Z0-9_\-]+)\. Otherwise route to (?P<else_target>[a-zA-Z0-9_\-]+)\.",
    re.IGNORECASE,
)


def load_tree(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def node_index(nodes: List[dict]) -> Dict[str, dict]:
    idx = {}
    for n in nodes:
        nid = n.get("id")
        if not nid:
            raise ValueError("Found node without id")
        if nid in idx:
            raise ValueError(f"Duplicate node id: {nid}")
        idx[nid] = n
    return idx


def validate_structure(tree: dict) -> Tuple[bool, List[str]]:
    errors: List[str] = []

    for field in ["tree_id", "start_node_id", "nodes"]:
        if field not in tree:
            errors.append(f"Missing top-level field: {field}")

    if errors:
        return False, errors

    nodes = tree["nodes"]
    if not isinstance(nodes, list) or not nodes:
        errors.append("nodes must be a non-empty list")
        return False, errors

    try:
        idx = node_index(nodes)
    except ValueError as e:
        return False, [str(e)]

    start_node_id = tree["start_node_id"]
    if start_node_id not in idx:
        errors.append(f"start_node_id not found: {start_node_id}")

    for n in nodes:
        nid = n.get("id", "<missing-id>")
        ntype = n.get("type")
        if ntype not in ALLOWED_TYPES:
            errors.append(f"{nid}: invalid node type: {ntype}")

        if "text" not in n:
            errors.append(f"{nid}: missing text")

        options = n.get("options", [])
        if not isinstance(options, list):
            errors.append(f"{nid}: options must be a list")
            continue

        if ntype == "end" and options:
            errors.append(f"{nid}: end node must not have options")

        if ntype != "end" and not options:
            errors.append(f"{nid}: non-end node must have at least one option")

        for i, opt in enumerate(options):
            if "text" not in opt or "target_node_id" not in opt:
                errors.append(f"{nid}: option {i + 1} missing text or target_node_id")
                continue
            t = opt["target_node_id"]
            if t not in idx:
                errors.append(f"{nid}: option {i + 1} points to unknown target: {t}")

        if ntype == "decision":
            rules = n.get("routing_rules", "")
            if not isinstance(rules, str) or not rules.strip():
                errors.append(f"{nid}: decision node missing routing_rules")
            elif not RULE_PATTERN.search(rules):
                errors.append(
                    f"{nid}: routing_rules not in supported deterministic pattern"
                )

            # Decision options should uniquely map to distinct targets
            targets = [opt.get("target_node_id") for opt in options if isinstance(opt, dict)]
            if len(set(targets)) != len(targets):
                errors.append(f"{nid}: decision options must target unique nodes")

    return len(errors) == 0, errors


def validate_signal_tagging(tree: dict) -> Tuple[bool, List[str]]:
    errors: List[str] = []
    for n in tree["nodes"]:
        if n.get("type") != "question":
            continue
        for i, opt in enumerate(n.get("options", [])):
            tags = SIGNAL_PATTERN.findall(opt.get("text", ""))
            if len(tags) != 1:
                errors.append(
                    f"{n['id']}: option {i + 1} must include exactly one signal tag [axis:value]"
                )
    return len(errors) == 0, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate deterministic reflection tree")
    parser.add_argument("--tree", required=True, help="Path to reflection-tree.json")
    args = parser.parse_args()

    try:
        tree = load_tree(args.tree)
    except Exception as e:  # pragma: no cover
        print(f"ERROR: could not load tree: {e}")
        return 1

    ok1, e1 = validate_structure(tree)
    ok2, e2 = validate_signal_tagging(tree)

    if not (ok1 and ok2):
        print("VALIDATION_FAILED")
        for err in e1 + e2:
            print(f"- {err}")
        return 1

    print("VALIDATION_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
