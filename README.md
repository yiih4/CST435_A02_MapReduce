Python MapReduce implementation of **Sentiment-Stratified Bag-of-Words (BoW)** on the Kaggle **Amazon Fine Food Reviews** dataset (`Reviews.csv`), using Python's standard library plus **NLTK** for built-in English stopword removal.

# Data Source
Download data source `Review.csv` from https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews?resource=download

# File Structure

| File | What it does |
| --- | --- |
| `preprocess.py` | Reads `Reviews.csv`, merges `Summary + Text`, removes duplicates, labels sentiment (`positive`/`neutral`/`negative`), writes `data/clean_reviews.tsv`, and prints dataset stats. |
| `split.py` | Splits `data/clean_reviews.tsv` evenly into `N` chunks (`chunk_0.tsv`, `chunk_1.tsv`, ...) for parallel containers. |
| `mapper.py` | Removes HTML tags & punctuation, filters NLTK English stopwords, and prints `sentiment:word\t1`. |
| `reducer.py` | Reads sorted `key\tcount` lines and sums the counts per word (`sentiment:word\ttotal`). Works both per-chunk (combiner) and globally (reducer). |
| `bow_walkthrough.ipynb` | Runs all 4 steps in order with short explanations and prints Top 10 words per sentiment. |
| `requirements.txt` | Python package list (`nltk` for English stopwords). |
| `Dockerfile` | Minimal `python:3.11-slim` image that installs `nltk`, pre-downloads stopwords at build time, and copies the 4 scripts. |

# How to Start
1. Download dataset from kaggle, put under `data/raw` folder
2. Run `bow_mapreduce.ipynb`