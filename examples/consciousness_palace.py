#!/usr/bin/env python3
"""Example: mine the consciousness-exploration notes into a palace.

Prints the commands for a three-step workflow: init, mine, search.
Run `python examples/consciousness_palace.py` to see the walkthrough, or
execute the commands directly against an installed `mempalace` CLI.
"""

NOTES_DIR = "examples/consciousness_notes"

QUERIES = [
    "how does DMN suppression relate to brain entropy",
    "what do astronauts and long-term meditators report in common",
    "is there evidence for quantum effects in cognition",
    "ego dissolution and unity consciousness",
    "Huxley reducing valve and predictive processing",
    "what frequencies are associated with meditative states",
]

print("Step 1: Initialize rooms from the notes folder")
print(f"  mempalace init {NOTES_DIR}")
print("\nStep 2: Mine the notes into drawers")
print(f"  mempalace mine {NOTES_DIR}")
print("\nStep 3: Run cross-note semantic queries")
for q in QUERIES:
    print(f"  mempalace search {q!r}")
