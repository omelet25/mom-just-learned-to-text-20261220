"""Entry for the make.fun one-liner bounty.

Writes the single text message to /output/entry.txt, as the program/v1
harness requires. The message is fixed, so every run is identical.
"""

import os

MESSAGE = (
    "DO NOT TELL YOUR SISTER BUT HER POTATO SALAD NEEDS PRAYER. "
    "ALSO THIS IS MOM. WHY IS EVERYONE IN THIS TEXT?"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.umask(0o022)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE + "\n")
    # The grader collects outputs as another user, so keep the file
    # readable by everyone.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
