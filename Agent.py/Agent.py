#!/usr/bin/env python3
"""
Daily Reflection Tree — CLI Agent

Usage:
    python agent.py
    python agent.py --demo victor      # Run persona demo (no input needed)
    python agent.py --demo victim      # Run persona demo (no input needed)

Requirements: Python 3.7+, no external dependencies.
"""

import json
import sys
import time
import os
import argparse
from datetime import datetime
from typing import Optional


# ─── DISPLAY HELPERS ─────────────────────────────────────────────────────────

COLORS = {
    "reset":  "\033[0m",
    "dim":    "\033[2m",
    "bold":   "\033[1m",
    "cyan":   "\033[36m",
    "green":  "\033[32m",
    "yellow": "\033[33m",
    "purple": "\033[35m",
    "red":    "\033[31m",
    "white":  "\033[97m",
}

NODE_COLORS = {
    "start":      "cyan",
    "question":   "white",
    "decision":   "dim",
    "reflection": "green",
    "bridge":     "yellow",
    "summary":    "purple",
    "end":        "cyan",
}

def c(color: str, text: str) -> str:
    """Wrap text in ANSI color."""
    return f"{COLORS.get(color, '')}{text}{COLORS['reset']}"

def clear_line():
    print()

def print_separator():
    print(c("dim", "─" * 60))

def print_header(text: str, color: str = "cyan"):
    print_separator()
    print(c(color, f"  {text}"))
    print_separator()

def slow_print(text: str, delay: float = 0.02):
    """Print text character by character for a human feel."""
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


# ─── STATE MACHINE ───────────────────────────────────────────────────────────

class ReflectionAgent:
    def __init__(self, tree_path: str, demo_persona: Optional[str] = None):
        with open(tree_path, "r") as f:
            self.tree_data = json.load(f)

        # Build a node index for O(1) lookup
        self.nodes = {node["id"]: node for node in self.tree_data["nodes"]}

        # Session state
        self.state = {
            "axis1": {"internal": 0, "external": 0, "dominant": None},
            "axis2": {"contribution": 0, "entitlement": 0, "dominant": None},
            "axis3": {"others": 0, "self": 0, "dominant": None},
            "answers": {},
            "date": datetime.now().strftime("%B %d, %Y"),
            "path": [],
        }

        self.demo_persona = demo_persona
        self.demo_answers = self._load_demo_answers(demo_persona)
        self.demo_index = 0

    def _load_demo_answers(self, persona: Optional[str]) -> list:
        """Pre-loaded answer sequences for demo transcripts."""
        personas = {
            "victor": [
                # A1_OPEN
                "smooth",
                # A1_Q1_HIGH (since smooth routes here)
                "prep",
                # A1_Q2
                "acted",
                # A2_OPEN
                "helped",
                # A2_Q1
                "fine",
                # A2_Q2
                "stepped_in",
                # A3_OPEN
                "team",
                # A3_Q1
                "checked_in",
                # A3_Q2
                "downstream",
            ],
            "victim": [
                # A1_OPEN
                "heavy",
                # A1_Q1_LOW (since heavy routes here)
                "stuck",
                # A1_Q2
                "passive",
                # A2_OPEN
                "unrecognized",
                # A2_Q1
                "frustrated",
                # A2_Q2
                "imbalanced",
                # A3_OPEN
                "self",
                # A3_Q1
                "heads_down",
                # A3_Q2
                "own_work",
            ],
        }
        return personas.get(persona, [])

    def _get_demo_input(self, options: list) -> dict:
        """Return the next pre-loaded demo answer."""
        if self.demo_index >= len(self.demo_answers):
            return options[0]  # fallback

        target_value = self.demo_answers[self.demo_index]
        self.demo_index += 1

        for opt in options:
            if opt.get("value") == target_value:
                return opt

        return options[0]  # fallback

    def interpolate(self, text: str) -> str:
        """Replace {placeholder} tokens with stored state values."""
        if not text:
            return text
        result = text

        # Replace answer references like {A1_OPEN.answer}
        for node_id, answer_label in self.state["answers"].items():
            result = result.replace(f"{{{node_id}.answer}}", answer_label)

        # Replace state references
        result = result.replace("{date}", self.state["date"])

        for axis in ["axis1", "axis2", "axis3"]:
            dominant = self.state[axis].get("dominant") or "mixed"
            result = result.replace(f"{{{axis}.dominant}}", dominant)

        return result

    def record_signal(self, signal: Optional[str]):
        """Increment tally for a given signal string like 'axis1:internal'."""
        if not signal:
            return
        parts = signal.split(":")
        if len(parts) == 2 and "=" not in signal:
            axis, pole = parts
            if axis in self.state and pole in self.state[axis]:
                self.state[axis][pole] += 1
        elif "dominant=" in signal:
            # e.g. "axis1:dominant=internal"
            axis_part, value_part = signal.split(":")
            _, dominant_value = value_part.split("=")
            if axis_part in self.state:
                self.state[axis_part]["dominant"] = dominant_value

    def resolve_dominant(self, axis: str):
        """Set dominant pole for an axis based on current tallies."""
        s = self.state[axis]
        poles = {k: v for k, v in s.items() if k != "dominant"}
        if not poles:
            return

        sorted_poles = sorted(poles.items(), key=lambda x: x[1], reverse=True)
        top_val = sorted_poles[0][1]
        top_count = sum(1 for _, v in sorted_poles if v == top_val)

        if top_count > 1 or top_val == 0:
            s["dominant"] = "mixed"
        else:
            s["dominant"] = sorted_poles[0][0]

    def evaluate_decision(self, node: dict) -> str:
        """Evaluate a decision node's conditions and return next node ID."""
        for option in node.get("options", []):
            condition = option.get("condition", "")
            next_id = option.get("next")

            if self._evaluate_condition(condition):
                return next_id

        # Fallback: return first option's next
        return node["options"][0]["next"]

    def _evaluate_condition(self, condition: str) -> bool:
        """Evaluate a condition string like 'axis1.internal >= 2'."""
        if not condition:
            return True

        # Handle compound conditions with AND
        if " AND " in condition:
            parts = condition.split(" AND ")
            return all(self._evaluate_simple_condition(p.strip()) for p in parts)

        return self._evaluate_simple_condition(condition)

    def _evaluate_simple_condition(self, condition: str) -> bool:
        """Evaluate a single condition expression."""
        condition = condition.strip()

        # Pattern: axis1.internal >= 2
        for op in [">=", "<=", "==", ">", "<", "!="]:
            if op in condition:
                left, right = condition.split(op)
                left = left.strip()
                right = right.strip()
                left_val = self._resolve_value(left)
                right_val = self._resolve_value(right)

                if op == ">=": return left_val >= right_val
                if op == "<=": return left_val <= right_val
                if op == "==": return left_val == right_val
                if op == ">":  return left_val > right_val
                if op == "<":  return left_val < right_val
                if op == "!=": return left_val != right_val

        return False

    def _resolve_value(self, token: str):
        """Resolve a token to its value from state or as literal."""
        token = token.strip()

        # axis1.internal style
        if "." in token:
            parts = token.split(".")
            obj = self.state
            for part in parts:
                if isinstance(obj, dict) and part in obj:
                    obj = obj[part]
                else:
                    return 0
            return obj if obj is not None else 0

        # Numeric literal
        try:
            return int(token)
        except ValueError:
            return token

    # ─── NODE RENDERERS ───────────────────────────────────────────────────────

    def render_start(self, node: dict) -> str:
        clear_line()
        print_header("🌙  DAILY REFLECTION", "cyan")
        clear_line()
        slow_print(c("white", f"  {self.interpolate(node['text'])}"), delay=0.015)
        clear_line()
        input(c("dim", "  Press Enter to begin... "))
        return node.get("target") or self._first_child(node["id"])

    def render_question(self, node: dict) -> str:
        clear_line()
        axis = node.get("axis", "")
        if axis:
            print(c("dim", f"  ◆ {axis}"))

        clear_line()
        slow_print(c("white", f"  {self.interpolate(node['text'])}"), delay=0.012)
        clear_line()

        options = node.get("options", [])
        for i, opt in enumerate(options, 1):
            print(c("cyan", f"  {i}.") + c("white", f"  {opt['label']}"))

        clear_line()

        if self.demo_persona:
            selected = self._get_demo_input(options)
            idx = options.index(selected) + 1
            print(c("dim", f"  [DEMO → {idx}] {selected['label']}"))
            time.sleep(0.5)
        else:
            while True:
                try:
                    raw = input(c("dim", f"  Your choice (1–{len(options)}): ")).strip()
                    idx = int(raw)
                    if 1 <= idx <= len(options):
                        selected = options[idx - 1]
                        break
                    else:
                        print(c("red", f"  Please enter a number between 1 and {len(options)}."))
                except (ValueError, KeyboardInterrupt):
                    print(c("red", "  Please enter a valid number."))

        # Record answer and signal
        self.state["answers"][node["id"]] = selected["label"]
        if selected.get("signal"):
            self.record_signal(selected["signal"])

        return node.get("target") or self._first_child(node["id"])

    def render_decision(self, node: dict) -> str:
        # Resolve dominants for any axis that has been scored
        for axis in ["axis1", "axis2", "axis3"]:
            if self.state[axis]["dominant"] is None:
                if any(v > 0 for k, v in self.state[axis].items() if k != "dominant"):
                    self.resolve_dominant(axis)

        return self.evaluate_decision(node)

    def render_reflection(self, node: dict) -> str:
        clear_line()
        print_header("💡  REFLECTION", "green")
        clear_line()
        slow_print(c("green", f"  {self.interpolate(node['text'])}"), delay=0.018)
        clear_line()
        input(c("dim", "  Press Enter to continue... "))
        self.record_signal(node.get("signal"))
        return node.get("target") or self._first_child(node["id"])

    def render_bridge(self, node: dict) -> str:
        clear_line()
        print(c("yellow", f"  ──  {self.interpolate(node['text'])}  ──"))
        clear_line()
        time.sleep(1.5 if self.demo_persona else 0)
        return node.get("target") or self._first_child(node["id"])

    def render_summary(self, node: dict) -> str:
        # Finalize all dominants
        for axis in ["axis1", "axis2", "axis3"]:
            self.resolve_dominant(axis)

        clear_line()
        print_header("📋  YOUR REFLECTION SUMMARY", "purple")
        clear_line()

        print(c("purple", f"  {self.interpolate(node['text'])}"))
        clear_line()

        # Axis summaries
        axis_labels = {
            "axis1": ("Agency", {"internal": "Victor — you drove today.", "external": "Victim — the day drove you.", "mixed": "Developing — some of both."}),
            "axis2": ("Contribution", {"contribution": "Giver — you added beyond what was required.", "entitlement": "Taker — the ledger was open.", "mixed": "Balanced — a reasonable mix."}),
            "axis3": ("Awareness", {"others": "Wide radius — others were in your frame.", "self": "Narrow radius — mostly self-focused.", "mixed": "Developing — glimpses of both."}),
        }

        for axis_key, (label, summaries) in axis_labels.items():
            dominant = self.state[axis_key].get("dominant") or "mixed"
            summary_text = summaries.get(dominant, "–")
            print(c("white", f"  {label}:") + c("dim", f" {summary_text}"))

        clear_line()

        # Closing reflection from lookup table
        key = "+".join([
            self.state["axis1"].get("dominant") or "mixed",
            self.state["axis2"].get("dominant") or "mixed",
            self.state["axis3"].get("dominant") or "mixed",
        ])
        closing = node.get("closing_reflections", {}).get(key)

        if closing:
            print_separator()
            slow_print(c("purple", f"  {self.interpolate(closing)}"), delay=0.014)

        clear_line()
        input(c("dim", "  Press Enter to close... "))
        return node.get("target") or self._first_child(node["id"])

    def render_end(self, node: dict) -> None:
        clear_line()
        print_separator()
        slow_print(c("cyan", f"  {node['text']}"), delay=0.05)
        print_separator()
        clear_line()

    # ─── RUNNER ───────────────────────────────────────────────────────────────

    def _first_child(self, parent_id: str) -> Optional[str]:
        """Find the first node whose parentId matches parent_id."""
        for node in self.tree_data["nodes"]:
            if node.get("parentId") == parent_id:
                return node["id"]
        return None

    def run(self):
        """Walk the tree from START to END."""
        current_id = "START"

        while current_id:
            node = self.nodes.get(current_id)
            if not node:
                print(c("red", f"  ERROR: Node '{current_id}' not found in tree."))
                break

            self.state["path"].append(current_id)
            node_type = node.get("type")

            if node_type == "start":
                current_id = self.render_start(node)
            elif node_type == "question":
                current_id = self.render_question(node)
            elif node_type == "decision":
                current_id = self.render_decision(node)
            elif node_type == "reflection":
                current_id = self.render_reflection(node)
            elif node_type == "bridge":
                current_id = self.render_bridge(node)
            elif node_type == "summary":
                current_id = self.render_summary(node)
            elif node_type == "end":
                self.render_end(node)
                break
            else:
                print(c("red", f"  Unknown node type: {node_type}"))
                break

        if self.demo_persona:
            print(c("dim", f"\n  Path taken: {' → '.join(self.state['path'])}"))


# ─── ENTRY POINT ─────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Daily Reflection Tree — CLI Agent")
    parser.add_argument("--tree", default="Reflectiontree.json", help="Path to tree JSON file")
    parser.add_argument("--demo", choices=["victor", "victim"], help="Run demo persona (no user input)")
    args = parser.parse_args()

    if not os.path.exists(args.tree):
        print(f"Error: Tree file not found at '{args.tree}'")
        print("Usage: python agent.py --tree path/to/reflection-tree.json")
        sys.exit(1)

    agent = ReflectionAgent(tree_path=args.tree, demo_persona=args.demo)
    agent.run()


if __name__ == "__main__":
    main()