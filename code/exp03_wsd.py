"""Experiment 3: Word Sense Disambiguation (WSD) using the Lesk algorithm."""
from common import setup
from nltk.tokenize import word_tokenize
from nltk.wsd import lesk

setup()

WORD = "bank"
SENTENCES = [
    "I went to the bank to deposit money.",
    "The river bank was muddy after the rain.",
]

for sentence in SENTENCES:
    sense = lesk(word_tokenize(sentence), WORD, pos="n")
    print("Sentence:", sentence)
    print("Sense   :", sense.name() if sense else "not found")
    print("Meaning :", sense.definition() if sense else "-")
    print()
