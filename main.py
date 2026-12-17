"""The Cold-Email Subject Line Formula — make.fun entry generator (stdlib only)."""
import os

ENTRY = 'Formula: {company} and {problem}? Example: Acme and onboarding? Worth a look?'


def self_check(entry):
    """Assert the brief constraints for this entry."""
    assert 1 <= len(entry) <= 280
    assert 'Formula:' in entry and 'Example:' in entry
    return True


def main():
    self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    return path


if __name__ == "__main__":
    main()
