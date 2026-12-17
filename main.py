"""The Cold-Email Subject Line Formula — make.fun entry generator (stdlib only)."""
import os

ENTRY = "Formula: {company}: {trigger} — {stale detail} still live? Worth fixing? Example: Acme: 3 new Austin hires — 'Day 1 at Beta' onboarding email still live? Worth fixing?"


def self_check(entry):
    """Assert the brief constraints for this entry."""
    assert 1 <= len(entry) <= 280
    assert len(entry.split()) < 40, len(entry.split())
    for slot in ('{company}', '{trigger}', '{stale detail}'):
        assert slot in entry, slot
    assert entry.count('Worth fixing?') == 2
    assert 'Acme' in entry and 'Austin' in entry
    assert '\n' not in entry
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
