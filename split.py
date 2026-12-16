"""
Split clean_reviews.tsv into N chunks for parallel Docker containers.

Usage:
    python split.py [input_tsv] [num_chunks] [output_dir]
"""

import os
import sys

input_tsv = sys.argv[1] if len(sys.argv) > 1 else "data/clean_reviews.tsv"
num_chunks = int(sys.argv[2]) if len(sys.argv) > 2 else 4
output_dir = sys.argv[3] if len(sys.argv) > 3 else "data/chunks"

os.makedirs(output_dir, exist_ok=True)

# Open N chunk files
chunk_files = [
    open(os.path.join(output_dir, f"chunk_{i}.tsv"), "w", encoding="utf-8", newline="\n")
    for i in range(num_chunks)
]
counts = [0] * num_chunks

# Distribute lines round-robin so every chunk gets an equal share
with open(input_tsv, "r", encoding="utf-8", errors="replace") as infile:
    for index, line in enumerate(infile):
        bucket = index % num_chunks
        chunk_files[bucket].write(line)
        counts[bucket] += 1

for f in chunk_files:
    f.close()

print(f"Split {sum(counts):,} lines into {num_chunks} chunks in '{output_dir}':")
for i, count in enumerate(counts):
    print(f"  chunk_{i}.tsv : {count:,} lines")
