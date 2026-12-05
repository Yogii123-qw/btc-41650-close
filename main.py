"""Write one Bitcoin price call.

The bounce off the crash low is fading.
Broken support now acts as resistance.
Thin weekend books help sellers pin the close.
One price and one sentence carry the whole call.
Nothing is fetched from any network here.
The same bytes come out on every run.
"""

import os

LINE = (
    "$41,650. The fading bounce carved a lower high, "
    "broken support flipped to resistance, and thin "
    "weekend books let sellers pin the close.\n"
)


def destination():
    """Pick the output path for this run.

    Graders mount an output folder for entries.
    A local folder usually has no such mount.
    Testing the folder first keeps both simple.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    """Write the fixed call once."""
    with open(destination(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
