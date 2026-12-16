FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt \
    && python3 -c "import nltk; nltk.download('stopwords', download_dir='/usr/local/nltk_data')"

COPY preprocess.py split.py mapper.py reducer.py /app/

CMD ["python3", "--version"]
