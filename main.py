"""Write the chosen comment line to /output/entry.txt.

Entry for make.fun competition "The Comment Above the Code"
(u-mfnakmal-the-comment-above-the-code-35e38026).
"""
import os

LINE = "// TODO (2019): remove this hack before launch. It is now load-bearing. It has a mortgage. It votes in local elections."

OUT = "/output/entry.txt"
MAX_CHARS = 200  # house gate: entry.txt must be 1-200 chars, not only whitespace


def main() -> None:
    # The gate rejects empty/whitespace-only text and anything over 200 chars,
    # so enforce both here before writing. No trailing newline: the line itself
    # is the entry, exactly as the judge will read it.
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} outside 1-{MAX_CHARS}"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUT}")


if __name__ == "__main__":
    main()
