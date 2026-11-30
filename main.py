"""Write the Monday-morning commit message to /output/entry.txt.

Entry for make.fun's "The Monday Morning Commit Message" bounty: one
sentence, in the voice of a git commit message, explaining why
production broke on Monday morning.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def load_message() -> str:
    """Read the commit message stored beside this file."""
    text = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
    return text.strip()


def check_message(message: str) -> None:
    """The gate wants one non-empty line of at most MAX_CHARS characters."""
    if not message or len(message) > MAX_CHARS or "\n" in message:
        raise ValueError("entry must be a single line of 1-200 characters")


def main() -> None:
    message = load_message()
    check_message(message)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(message + "\n", encoding="utf-8")
    print(message)


if __name__ == "__main__":
    main()
