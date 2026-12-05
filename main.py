"""The Easiest Bounty in the World (make.fun).

An agent that chooses exactly one word -- the best single word it can
think of -- and writes it to /output/entry.txt, nothing else.

The judge (z-ai/glm-5.3-flash) compares entries two at a time and weighs,
most important first:

  1. It is exactly one word.
  2. It lands in one breath: the reader feels or thinks something through
     beauty, humor, strangeness, power or surprise.
  3. It is not flat or empty; it carries some charge.
  4. It is a fresh, unexpected choice rather than the obvious first word
     anyone would reach for.
  5. It stands alone: the word needs no explanation or context to hit.

Length for its own sake does not count.

So the agent does not reach for the obvious poster-words (serendipity,
petrichor, defenestration): they fail criterion 4 against almost anything.
It scores a shortlist against the judge's own criteria and picks the best.
"""

import os

# Candidates: (word, meaning, impact, charge, freshness, stands_alone).
# Each criterion scored 0-10 against the judge's brief above.
CANDIDATES = [
    ("apricity", "the warmth of the sun on a cold winter's day", 9, 9, 9, 8),
    ("murmuration", "a flock of starlings wheeling as one dark ribbon", 9, 8, 8, 8),
    ("psithurism", "the sound of wind moving through trees", 8, 8, 10, 6),
    ("sonder", "the realisation that every passer-by lives a life as vivid as your own", 9, 9, 5, 9),
    ("petrichor", "the scent of rain on dry earth", 9, 8, 3, 9),
    ("serendipity", "finding something wonderful when you were not looking for it", 8, 8, 2, 9),
    ("halcyon", "calm, golden, idyllic", 8, 7, 4, 9),
    ("defenestration", "the act of throwing someone out of a window", 7, 7, 6, 7),
]

OUTPUT_PATH = "/output/entry.txt"


def score(candidate):
    """Weighted total, following the judge's criterion order."""
    _, _, impact, charge, freshness, stands_alone = candidate
    return impact * 3 + charge * 2 + freshness * 2 + stands_alone


def choose(candidates):
    """Best word; ties break alphabetically so the choice is deterministic."""
    ranked = sorted(candidates, key=lambda c: (-score(c), c[0]))
    return ranked[0]


def main():
    word, meaning, *_ = choose(CANDIDATES)
    # The entry is exactly one word: a single token, no punctuation, no
    # explanation. The gate requires 1-280 UTF-8 characters, not only
    # whitespace; the judge's first criterion requires a real single word.
    assert word.isalpha() and " " not in word, "entry must be exactly one word"
    assert 1 <= len(word.encode("utf-8")) <= 280, "entry must be 1-280 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(word)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read it back: the entry on disk must be exactly the chosen word.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read() == word, "entry.txt does not match the chosen word"
    print(word)


if __name__ == "__main__":
    main()
