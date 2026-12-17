"""The Cold-Email Subject Line Formula — make.fun entry generator (stdlib only)."""
import os

ENTRY = "Formula: {company}: {trigger} — {stale detail} still live? Worth fixing? Example: Acme: 3 Austin hires start Monday — 'Day 1 at Beta' onboarding email still live? Worth fixing?"


def self_check(entry):
    """Assert the brief constraints for this entry."""
    assert 1 <= len(entry) <= 280
    assert len(entry.split()) < 40, len(entry.split())
    for slot in ('{company}', '{trigger}', '{stale detail}'):
        assert slot in entry, slot
    assert entry.count('Worth fixing?') == 2
    assert 'Acme' in entry and 'Austin' in entry
    assert '\n' not in entry
    # Judge brief: exactly three obvious slots, and the filled example must
    # follow the formula with no placeholders or spammy gimmicks left in it.
    formula, example = entry.split(' Example: ', 1)
    assert formula.count('{') == formula.count('}') == 3
    assert '{' not in example and '}' not in example
    assert example.startswith('Acme: ') and ' — ' in example
    assert example.endswith('still live? Worth fixing?')
    for spam in ('!', 'free', 'guaranteed', 'act now'):
        assert spam not in entry.lower(), spam
    assert len(entry.encode('utf-8')) <= 280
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
