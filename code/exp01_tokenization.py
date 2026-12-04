"""Experiment 1: Text tokenization and stop-word removal."""
from common import setup
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize

setup()

TEXT = "Natural language processing is fun. It helps computers understand human language!"

sentences = sent_tokenize(TEXT)
words = word_tokenize(TEXT)
stop = set(stopwords.words("english"))
filtered = [w for w in words if w.lower() not in stop and w.isalnum()]

print("Sentences  :", sentences)
print("Word tokens:", words)
print("No stopwords:", filtered)
