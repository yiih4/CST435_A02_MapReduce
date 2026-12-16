"""
Classic MapReduce Mapper for Bag-of-Words.

Reads cleaned lines ("sentiment<TAB>text") from stdin (or an optional file path),
cleans HTML/punctuation, removes NLTK English stopwords, and prints:
    sentiment:word<TAB>1

Usage:
    python mapper.py < data/clean_reviews.tsv
    python mapper.py data/chunks/chunk_0.tsv
"""

import html
import re
import sys
import nltk
from nltk.corpus import stopwords

# load NLTK's built-in English stopword list (auto-downloads once if missing)
try:
    STOPWORDS = set(stopwords.words("english"))
except LookupError:
    nltk.download("stopwords", quiet=True)
    STOPWORDS = set(stopwords.words("english"))

# optional command-line argument for input file path; defaults to stdin
if len(sys.argv) > 1:
    infile = open(sys.argv[1], "r", encoding="utf-8", errors="replace")
else:
    sys.stdin.reconfigure(encoding="utf-8", errors="replace")
    infile = sys.stdin

for line in infile:
    # split into sentiment and text. if the line is malformed, skip it
    parts = line.strip().split("\t", 1)
    if len(parts) != 2:
        continue

    sentiment, text = parts

    # clean review text
    # convert HTML entities (&amp;, &quot;), strip HTML tags (<br />), and lowercase
    text = re.sub(r"<[^>]+>", " ", html.unescape(text)).lower()

    # keep only English letters (removes punctuation and numbers)
    words = re.findall(r"[a-z]+", text)

    # emit key-value pair: "sentiment:word\t1"
    for word in words:
        if len(word) >= 3 and word not in STOPWORDS:
            print(f"{sentiment}:{word}\t1")

if len(sys.argv) > 1:
    infile.close()
