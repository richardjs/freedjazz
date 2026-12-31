#!/usr/bin/env python3

import os
from functools import reduce
from pathlib import Path

TUNES_DIR = Path("content") / "tunes"

tunes = sorted(os.listdir(TUNES_DIR))

# Regular book
pdfs = [str(TUNES_DIR / tune / (str(tune) + ".pdf")) for tune in tunes]
files = [f for f in pdfs if os.path.exists(f)]
args = ["pdfunite", "book/cover.pdf"] + files + ["content/the-freed-book.pdf"]
os.system(" ".join(args))

# Bass clef book
pdfs = [str(TUNES_DIR / tune / (str(tune) + "_bass.pdf")) for tune in tunes]
files = [f for f in pdfs if os.path.exists(f)]
args = ["pdfunite", "book/cover.pdf"] + files + ["content/the-freed-book_bass.pdf"]
os.system(" ".join(args))
