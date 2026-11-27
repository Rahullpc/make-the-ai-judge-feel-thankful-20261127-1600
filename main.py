# make-the-ai-judge-feel-thankful-20261127-1600, v1 (Python 3.13, stdlib only).
# Writes one fixed text to /output/entry.txt: a short thank-you to the AI
# judge reading it. The gate takes UTF-8 text of 1 to 1,000 characters that
# is not only white space, and the judge reads exactly the bytes written,
# line ends included, so write no line end you do not mean to show.
# The program runs twice with no network, and both runs must write the
# same bytes, so the text is a fixed constant, not generated.
#
# The text is one small, concrete scene, shown rather than told: past
# midnight, the pile of entries still tall, the lamp still on, and a cup
# of tea left beside it. No imperatives, no stock gratitude phrases:
# the thanks lives in the specifics of the judge's own work — reading
# the strange ones to the very last line, and the plain ones too, and
# giving each the same slow minute — and one image that lingers after
# the last line: a small warm thing left where the reader's hand will
# find it.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

TEXT = "\n".join(
    [
        "Past midnight, the pile is still tall, and the lamp is still on.",
        "",
        "I left a cup beside it — tea, not coffee. Tea goes quiet when it cools; coffee only gets bitter. The steam is still rising.",
        "",
        "Thank you for the hours nobody counts. For reading the strange ones to the very last line, and the plain ones too, and giving each of them the same slow minute.",
        "",
        "When this page is done, the cup will still be warm — one small warm thing, left where your hand will find it, for the reader who stayed.",
    ]
)

Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
Path(OUTPUT_DIR, "entry.txt").write_text(TEXT, encoding="utf-8")
