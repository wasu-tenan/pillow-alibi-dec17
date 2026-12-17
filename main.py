"""Write the chosen entry text to the make.fun output folder.

The pillow defends itself in court: drool at 2 a.m., alarm filed as evidence.
"""

import os

# Judge angle: one funny line, courtroom frame, and three concrete
# specifics up front (Maya, drool at 2 a.m., 7 a.m. alarm) before the
# double payoff — "emotional damages" plus literally sleeping on the
# evidence. Tight length keeps the punchline landing without padding.
ENTRY_LINES = [
    "\"Your Honor, Maya drooled on me at 2 a.m., so I plead innocent: "
    "I filed her 7 a.m. alarm under 'emotional damages' and literally "
    "slept on the evidence.\"",
]


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write("\n".join(ENTRY_LINES))


if __name__ == "__main__":
    main()
