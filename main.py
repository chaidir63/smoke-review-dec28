"""Notes of Butter, Shallot, Regret"""

import os

TEXT = "The pan sauce had notes of butter, shallot, and the exact moment the chef remembered the burner was still on."


def validate():
    assert TEXT, "TEXT must be non-blank"
    assert 1 <= len(TEXT) <= 160, "TEXT must be 1..160 characters"


CANDIDATE_PATHS = ("/output/entry.txt", "./output/entry.txt")


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    validate()
    for p in CANDIDATE_PATHS:
        try:
            write_entry(p)
            break
        except OSError:
            continue
