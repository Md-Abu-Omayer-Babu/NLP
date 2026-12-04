"""Experiment 5: Part-of-speech (POS) tagging and word POS identification."""
from common import setup
from nltk import pos_tag, word_tokenize

setup()

TEXT = "The quick brown fox jumps over the lazy dog."
TARGET = "jumps"

tags = pos_tag(word_tokenize(TEXT))
print("Tagged sentence:", tags)

word, tag = next((w, t) for w, t in tags if w.lower() == TARGET)
print(f"POS of '{word}': {tag}")
