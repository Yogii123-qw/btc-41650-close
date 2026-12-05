"""One Bitcoin close call for tomorrow.

The market just printed a hard down day.
A weak bounce ran into old support overhead.
That shelf now acts as a ceiling instead.
Weekend order books stay thin and jumpy.
Sellers can lean on the close with little size.
So the call sits below the bounce high.
It also sits above the crash low print.
One number carries the whole view here.
One sentence carries the reason behind it.
Nothing is fetched while this program runs.
No account or key is needed to run it.
Every run writes the exact same bytes.
The gate file is the only output made.
A trailing newline ends the single line.
The price uses a comma as thousands mark.
"""

import os

CALL = (
    "$41,650. The fading bounce carved a lower high, "
    "broken support flipped to resistance, and thin "
    "weekend books let sellers pin the close.\n"
)


def output_path():
    """Return where the gate file belongs.

    A mounted output folder wins when present.
    Otherwise the current folder is used.
    That keeps local runs simple to inspect.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    """Write the call once, then stop."""
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CALL)


if __name__ == "__main__":
    main()
