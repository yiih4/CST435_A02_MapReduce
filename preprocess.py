import csv
import os
import sys

# Default file paths (can be overridden from command line)
input_csv = sys.argv[1] if len(sys.argv) > 1 else "data/raw/Reviews.csv"
output_tsv = sys.argv[2] if len(sys.argv) > 2 else "data/clean_reviews.tsv"

os.makedirs(os.path.dirname(output_tsv) or ".", exist_ok=True)

total_rows = 0
duplicates = 0
clean_rows = 0
total_words = 0
sentiment_counts = {"positive": 0, "neutral": 0, "negative": 0}
seen_reviews = set()

with (
    open(input_csv, "r", encoding="utf-8", errors="replace", newline="") as infile,
    open(output_tsv, "w", encoding="utf-8", newline="\n") as outfile,
):
    reader = csv.DictReader(infile)

    for row in reader:
        total_rows += 1

        try:
            score = int(row["Score"])
        except (ValueError, KeyError):
            continue
        
        # assign sentiment based on score
        if score >= 4:
            sentiment = "positive"
        elif score == 3:
            sentiment = "neutral"
        else:
            sentiment = "negative"

        # remove duplicate reviews for product variants
        dedup_key = (row["UserId"], row["Time"], row["Text"])
        if dedup_key in seen_reviews:
            duplicates += 1
            continue
        seen_reviews.add(dedup_key)

        # combine Summary + Text and replace newlines/tabs with spaces
        text = (row["Summary"] + " " + row["Text"]).replace("\r", " ").replace("\n", " ").replace("\t", " ").strip()
        if not text:
            continue

        outfile.write(f"{sentiment}\t{text}\n")

        clean_rows += 1
        sentiment_counts[sentiment] += 1
        total_words += len(text.split())

# Print summary statistics 
raw_mb = os.path.getsize(input_csv) / (1024 * 1024)
clean_mb = os.path.getsize(output_tsv) / (1024 * 1024)

print("=== Dataset Preprocessing Summary ===")
print(f"Input CSV file     : {input_csv} ({raw_mb:.2f} MB)")
print(f"Output TSV file    : {output_tsv} ({clean_mb:.2f} MB)")
print(f"Raw review records : {total_rows:,}")
print(f"Duplicates removed : {duplicates:,}")
print(f"Clean reviews/lines: {clean_rows:,}")
print(f"Total raw words    : {total_words:,}")
print(f"Positive (4-5): {sentiment_counts['positive']:,}")
print(f"Neutral  (3)  : {sentiment_counts['neutral']:,}")
print(f"Negative (1-2): {sentiment_counts['negative']:,}")
