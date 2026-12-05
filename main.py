"""Your Job in 2027: The Sharpest Line.

Writes one line to /output/entry.txt: a single-sentence prediction about
what AI does to a notary's job by 2027.

The line (123 characters, one sentence):
    By 2027, AI will forge any signature flawlessly, and the notary's
    only job will be swearing she watched a stranger sign it.

Why this line: a notary's whole job is witnessing -- verifying identity
and swearing she watched the signing happen. Perfect AI forgery voids
exactly that, leaving only the oath itself. One beat, no setup. The
voice-actor angle in v1 was crowded (three existing entries, one with
the same "own voice" twist); the notary angle is unused in the field.

Deterministic: stdlib only, no time, no randomness, no network. The only
input is an optional output-path override via MAKEFUN_OUTPUT
(default /output/entry.txt).
"""

import os

LINE = (
    "By 2027, AI will forge any signature flawlessly, and the notary's "
    "only job will be swearing she watched a stranger sign it."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> None:
    # Gate self-check: the sealed scorer only accepts 1-140 characters,
    # one sentence, no leading/trailing whitespace. Fail loudly here
    # rather than shipping an entry the gate would refuse.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE == LINE.strip(), "line must not have leading/trailing whitespace"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"
    output_path = os.environ.get("MAKEFUN_OUTPUT", DEFAULT_OUTPUT)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
