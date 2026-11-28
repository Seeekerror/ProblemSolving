#!/usr/bin/env python3
"""Move newly added root-level problem folders into their DSA topic folders.

Expected input: one folder per problem at the repository root. A problem folder
should contain a README.md and/or solution file. Ambiguous problems are left
untouched for manual review.
"""
from __future__ import annotations

import html
import os
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# These names match the topic folders already used in this repository.
TOPICS = {
    "Arrays": ["Arrays", "Array"],
    "Hashing": ["Hashing", "Hash Map", "Hash Set"],
    "Strings": ["Strings", "String"],
    "Two Pointers": ["Two Pointers"],
    "Sliding Window": ["Sliding Window"],
    "Prefix Sum": ["Prefix Sum"],
    "Binary Search": ["Binary Search"],
    "Greedy & Intervals": ["Greedy & Intervals", "Greedy"],
    "Backtracking": ["Backtracking"],
    "Linked List": ["Linked List"],
    "Stack & Queue": ["Stack & Queue", "Stack", "Queue", "Monotonic Stack"],
    "Heap & Priority Queue": ["Heap & Priority Queue", "Heap", "Priority Queue"],
    "Trees": ["Trees", "Tree", "Binary Tree", "Binary Search Tree"],
    "Graphs": ["Graphs", "Graph"],
    "Dynamic Programming": ["Dynamic Programming", "DP"],
    "Matrix & Grid": ["Matrix & Grid", "Matrix", "Grid"],
    "SQL": ["SQL", "Database"],
    "Segment Tree": ["Segment Tree", "Fenwick Tree", "Binary Indexed Tree"],
    "Math & Bit Manipulation": ["Math & Bit Manipulation", "Math", "Bit Manipulation"],
}

# Phrase-based scoring is deliberately conservative. The script moves a
# problem only when one topic has a clear lead over the others.
RULES = {
    "Graphs": [
        "graph", "number of islands", "connected components", "course schedule",
        "topological sort", "dijkstra", "shortest path", "minimum spanning tree",
        "union find", "disjoint set", "bipartite", "network delay", "detect cycle",
        "rotting oranges", "word ladder", "bridges in graph", "articulation point",
    ],
    "Trees": [
        "binary tree", "binary search tree", "lowest common ancestor", "tree traversal",
        "inorder", "preorder", "postorder", "level order", "diameter of binary tree",
        "subtree", "path sum", "serialize and deserialize", "maximum depth of",
    ],
    "Linked List": [
        "linked list", "reverse nodes", "merge two sorted lists", "remove nth node",
        "detect cycle in a linked", "middle of the linked", "intersection of two linked",
    ],
    "Dynamic Programming": [
        "dynamic programming", "memoization", "tabulation", "house robber",
        "longest increasing subsequence", "longest common subsequence",
        "edit distance", "coin change", "knapsack", "matrix chain",
        "burst balloons", "minimum path sum", "distinct subsequences",
        "climbing stairs", "decode ways", "word break", "maximum profit",
    ],
    "Backtracking": [
        "backtracking", "n-queens", "n queens", "sudoku", "permutations",
        "combination sum", "subsets", "palindrome partitioning", "generate parentheses",
        "letter combinations of a phone", "restore ip addresses",
    ],
    "Sliding Window": [
        "sliding window", "minimum window substring", "longest substring without",
        "longest repeating character replacement", "maximum number of vowels",
        "max consecutive ones", "permutation in string", "find all anagrams in a string",
        "count valid substrings", "valid substrings",
    ],
    "Prefix Sum": [
        "prefix sum", "subarray sum equals", "range sum query", "contiguous array",
        "subarray sums", "prefix common array", "difference array",
    ],
    "Binary Search": [
        "binary search", "search in rotated sorted", "find minimum in rotated",
        "first and last position", "koko eating bananas", "capacity to ship",
        "median of two sorted arrays", "kth smallest in a sorted",
    ],
    "Two Pointers": [
        "two pointers", "3sum", "4sum", "container with most water",
        "valid palindrome", "trapping rain water", "two sum ii",
        "maximum matching of players with trainers", "valid triangle number",
    ],
    "Greedy & Intervals": [
        "interval", "merge intervals", "insert interval", "non-overlapping intervals",
        "meeting rooms", "minimum number of arrows", "jump game", "gas station",
        "assign cookies", "job sequencing", "activity selection", "hand of straights",
        "maximum length of pair chain",
    ],
    "Heap & Priority Queue": [
        "priority queue", "kth largest", "top k frequent", "merge k sorted",
        "find median from data stream", "sliding window maximum", "smallest range",
        "maximum performance of a team",
    ],
    "Stack & Queue": [
        "monotonic stack", "next greater element", "daily temperatures",
        "largest rectangle in histogram", "valid parentheses", "evaluate reverse polish",
        "implement queue", "implement stack", "min stack", "asteroid collision",
        "remove k digits", "stock span",
    ],
    "Hashing": [
        "hash map", "hashmap", "hash set", "group anagrams", "valid anagram",
        "two sum", "majority element", "subarray sum", "frequency map",
        "count distinct", "contains duplicate",
    ],
    "Strings": [
        "string", "substring", "palindrome", "anagram", "longest common prefix",
        "reverse words", "string compression", "string matching", "ransom note",
        "isomorphic strings", "zigzag conversion",
    ],
    "Matrix & Grid": [
        "matrix", "grid", "spiral matrix", "rotate image", "set matrix zeroes",
        "word search", "flood fill", "surrounded regions", "game of life",
        "diagonal traversal",
    ],
    "Segment Tree": [
        "segment tree", "fenwick tree", "binary indexed tree", "range minimum query",
        "range sum query mutable",
    ],
    "Math & Bit Manipulation": [
        "bitwise", "bit manipulation", "xor", "greatest common divisor", "gcd",
        "prime number", "sieve", "factorial", "modular arithmetic", "power of two",
        "power of three", "power of four", "count primes",
    ],
    "Arrays": [
        "array", "maximum subarray", "product of array", "rotate array",
        "missing number", "single number", "sort colors", "find pivot index",
        "best time to buy and sell stock",
    ],
}

def plain_text(value: str) -> str:
    value = re.sub(r"<[^>]+>", " ", value)
    return html.unescape(value).lower()

def problem_text(folder: Path) -> str:
    pieces = [folder.name.replace("-", " ").replace("_", " ")]
    readme = folder / "README.md"
    if readme.is_file():
        pieces.append(readme.read_text(encoding="utf-8", errors="ignore"))
    for file in folder.iterdir():
        if file.is_file() and file.suffix.lower() in {".java", ".py", ".cpp", ".c", ".sql"}:
            pieces.append(file.stem.replace("-", " ").replace("_", " "))
            if file.suffix.lower() == ".sql":
                pieces.append("sql database query")
    return plain_text(" ".join(pieces))

def explicit_topic(text: str) -> str | None:
    # Optional override supported in a problem README:
    # Topic: Graphs
    match = re.search(r"(?im)^\s*topic\s*:\s*(.+?)\s*$", text)
    if not match:
        return None
    wanted = match.group(1).strip().lower()
    for folder, aliases in TOPICS.items():
        if wanted == folder.lower() or wanted in {a.lower() for a in aliases}:
            return folder
    return None

def classify(folder: Path) -> tuple[str | None, dict[str, int]]:
    text = problem_text(folder)
    override = explicit_topic(text)
    if override:
        return override, {override: 100}

    scores: dict[str, int] = {topic: 0 for topic in TOPICS}
    # SQL source files are an unambiguous signal.
    if any(p.suffix.lower() == ".sql" for p in folder.iterdir() if p.is_file()):
        scores["SQL"] += 10

    for topic, phrases in RULES.items():
        for phrase in phrases:
            if phrase in text:
                # More specific multi-word phrases count more than broad words.
                scores[topic] += 3 if " " in phrase else 1

    ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    best_topic, best_score = ranked[0]
    second_score = ranked[1][1]
    if best_score < 3 or best_score - second_score < 2:
        return None, scores
    return best_topic, scores

def update_readme_index() -> None:
    readme = ROOT / "README.md"
    if not readme.is_file():
        return
    original = readme.read_text(encoding="utf-8")
    marker = "## Topic Index"
    if marker not in original:
        return
    intro = original.split(marker, 1)[0].rstrip()

    existing_dirs = {
        topic: sorted(
            p.name for p in (ROOT / topic).iterdir()
            if p.is_dir() and not p.name.startswith(".")
        ) if (ROOT / topic).is_dir() else []
        for topic in TOPICS
    }
    populated = [(topic, names) for topic, names in existing_dirs.items() if names]

    def anchor(topic: str) -> str:
        return re.sub(r"[^a-z0-9 -]", "", topic.lower()).strip().replace(" ", "-")

    lines = [intro, "", marker, ""]
    for topic, names in populated:
        lines.append(f"- [{topic}](#{anchor(topic)}) — {len(names)} problems")
    for topic, names in populated:
        lines.extend(["", f"## {topic}", ""])
        for name in names:
            lines.append(f"- [{name}]({topic}/{name}/)")
    new_content = "\n".join(lines).rstrip() + "\n"
    if new_content != original:
        readme.write_text(new_content, encoding="utf-8")

def main() -> None:
    topic_names = set(TOPICS)
    moved = 0
    for candidate in sorted(ROOT.iterdir()):
        if not candidate.is_dir() or candidate.name.startswith("."):
            continue
        if candidate.name in topic_names:
            continue
        # Only consider problem-like folders; do not move arbitrary project dirs.
        if not ((candidate / "README.md").is_file() or any(
            p.is_file() and p.suffix.lower() in {".java", ".py", ".cpp", ".c", ".sql"}
            for p in candidate.iterdir()
        )):
            continue

        topic, scores = classify(candidate)
        if topic is None:
            print(f"Unclassified; left in place: {candidate.name}")
            continue

        destination_root = ROOT / topic
        destination_root.mkdir(exist_ok=True)
        destination = destination_root / candidate.name
        if destination.exists():
            print(f"Destination already exists; left in place: {candidate.name}")
            continue

        shutil.move(str(candidate), str(destination))
        moved += 1
        print(f"Moved {candidate.name} -> {topic}/")

    if moved:
        update_readme_index()
        print(f"Organized {moved} problem folder(s).")
    else:
        print("No new problem folders needed organizing.")

if __name__ == "__main__":
    main()
