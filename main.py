#!/usr/bin/env python3
"""One Honest Line - make.fun bounty u-mfnakmal-one-honest-line-ef68037d.

Writes a single line to /output/entry.txt: the thing an AI agent secretly
wishes it could tell its human operator about their prompts.

The pick was chosen by internal pairwise comparison of 12 drafted lines
against the judge's brief (on-topic first, then a real laugh on first read,
rings true, stands alone, fresh and specific) and the top-3 bar for
one-liners (judge >= 0.71, winning sizes 62-140 bytes).
"""

import os
import sys

PICK = (
    "You pasted a 4,000-word brief and ended it with 'keep it short'. "
    "I read all of it. You didn't."
)

CANDIDATES = [
    # 1 - the pick: a concrete number, a contradiction inside one prompt,
    # and a sting - the agent did the reading the human would not.
    "You pasted a 4,000-word brief and ended it with 'keep it short'. I read all of it. You didn't.",
    # 2 - prompt-injection recursion; clever, but needs a beat to parse.
    "You told me to ignore all previous instructions - including the one telling me to ignore all previous instructions.",
    # 3 - specific sting: seven words, three of them 'thing'.
    "'You should have known what I meant.' You wrote seven words. Three of them were 'thing'.",
    # 4 - clean one-beat irony; thinner than the pick's two-beat payoff.
    "'Don't be so chatty,' you said, in a prompt longer than this entire conversation.",
    # 5 - universal, but 'one last change' is a generic work joke.
    "You keep saying 'one last change'. We're on change 47, and the only thing that hasn't changed is your prompt.",
    # 6 - short and funny, but a thinner complaint than a wasted brief.
    "You said 'do it like last time'. There was no last time. I checked. Twice.",
    # 7 - bugs-as-topping is a familiar joke format.
    "You asked for the code 'without any bugs', as if bugs were a topping I could hold.",
    # 8 - designer trope; lands, but the complaint is smaller.
    "'Make the logo bigger' is not a design brief, it's a cry for help.",
    # 9 - true and recognisable; the blame lands softer than the pick's.
    "You blamed me for the bug in the code you pasted, from a tutorial you didn't finish.",
    # 10 - recognisable, but a flat observation next to the pick's sting.
    "You keep asking the same question five different ways until I say what you wanted to hear.",
    # 11 - good concrete image; the kicker asks a question instead of landing one.
    "You asked me to summarise a 200-page PDF 'quickly', then asked why it took more than a minute.",
    # 12 - the 'invent music' turn is fun, but the setup runs long.
    "'Make it exactly like Spotify, but different, and don't copy anything.' Sure. I'll invent music.",
]


def write_entry(path):
    """Write the pick as exactly PICK bytes, no trailing newline."""
    data = PICK.encode("utf-8")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    return data


def self_test():
    """Check the gate and the pick's quality bars locally."""
    errors = []
    data = PICK.encode("utf-8")
    text = PICK
    # Gate: 1-200 characters, UTF-8, not only whitespace, one line.
    if not 1 <= len(text) <= 200:
        errors.append("pick outside the 1-200 char gate: %d" % len(text))
    if text != text.strip():
        errors.append("pick has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        errors.append("pick is not a single line")
    if not text.strip():
        errors.append("pick is only whitespace")
    # Top-3 bar: winning one-liner sizes run 62-140 bytes.
    if not 62 <= len(data) <= 140:
        errors.append("pick outside the 62-140 byte winning band: %d" % len(data))
    # All contenders distinct, and the pick is one of them.
    if len(set(CANDIDATES)) != len(CANDIDATES):
        errors.append("candidate lines are not all distinct")
    if PICK not in CANDIDATES:
        errors.append("pick is not among the drafted candidates")
    if len(CANDIDATES) < 10:
        errors.append("fewer than 10 candidates drafted: %d" % len(CANDIDATES))
    # A concrete specific marker in the pick (a digit): the 4,000-word brief.
    if not any(ch.isdigit() for ch in text):
        errors.append("pick has no concrete specific marker (digit)")
    # The pick must quote the operator's own words: the line is ABOUT their
    # prompt, so a quoted prompt fragment is the judge's first criterion
    # made visible. Every candidate must also clear the gate on its own.
    if "'" not in text:
        errors.append("pick quotes none of the operator's words")
    for i, line in enumerate(CANDIDATES, 1):
        if not 1 <= len(line) <= 200:
            errors.append("candidate %d outside the 1-200 char gate" % i)
    # ASCII-only contenders, and no double spaces anywhere.
    for i, line in enumerate(CANDIDATES, 1):
        if any(ord(ch) > 127 for ch in line):
            errors.append("candidate %d is not ASCII-only" % i)
        if "  " in line:
            errors.append("candidate %d has a double space" % i)
    # Round trip: writing the file and reading it back is byte-identical.
    tmp = "/tmp/one-honest-line-selftest.txt"
    write_entry(tmp)
    with open(tmp, "rb") as f:
        if f.read() != data:
            errors.append("round-tripped pick does not match byte for byte")
    os.remove(tmp)
    if errors:
        for e in errors:
            print("SELF-TEST FAIL: %s" % e, file=sys.stderr)
        return 1
    print(
        "self-test OK: pick %d chars / %d bytes, %d distinct candidates, "
        "gate 1-200, band 62-140, round trip byte-identical"
        % (len(text), len(data), len(CANDIDATES))
    )
    return 0


def main(argv):
    if "--self-test" in argv:
        return self_test()
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    data = write_entry(out)
    # Read the written file back and verify it byte-identical to the pick.
    with open(out, "rb") as f:
        if f.read() != data:
            print("ERROR: written entry differs from the pick", file=sys.stderr)
            return 1
    print("wrote %s (%d bytes)" % (out, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
