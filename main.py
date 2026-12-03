"""Write the final boss name to /output/entry.txt."""

import os


# The whole entry is this one name, and nothing else.
BOSS_NAME = "Malakor, Architect of the Unsaved Progress"


def main():
    # The grader reads the entry from /output/entry.txt.
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(BOSS_NAME)


if __name__ == "__main__":
    main()
