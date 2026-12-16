"""
(Reduce): Classic MapReduce Reducer for Bag-of-Words.

Reads SORTED "key<TAB>count" lines from stdin (or an optional file path),
sums the counts for each identical key, and prints:
    sentiment:word<TAB>total_count

Because the input and output share the same "key<TAB>count" format, this same
script can be used both as a local combiner inside each mapper container AND as
the final global reducer.

Usage:
    python mapper.py data/clean_reviews.tsv | sort | python reducer.py
"""

import sys

if len(sys.argv) > 1:
    infile = open(sys.argv[1], "r", encoding="utf-8", errors="replace")
else:
    sys.stdin.reconfigure(encoding="utf-8", errors="replace")
    infile = sys.stdin

current_key = None
current_count = 0

for line in infile:
    # split into key and count. if the line is malformed, skip it
    parts = line.strip().split("\t")
    if len(parts) != 2:
        continue

    key = parts[0]
    count = int(parts[1])

    # if the key is the same as the previous one, accumulate the count; otherwise, print the previous key and reset
    if key == current_key:
        current_count += count
    else:
        if current_key is not None:
            print(f"{current_key}\t{current_count}")
        current_key = key
        current_count = count

# Output the final key after the loop finishes
if current_key is not None:
    print(f"{current_key}\t{current_count}")

if len(sys.argv) > 1:
    infile.close()
