"""Experiment 4: Stemming with different NLTK stemmers."""
from common import setup
from nltk.stem import LancasterStemmer, PorterStemmer, RegexpStemmer, SnowballStemmer

setup()

stemmers = {
    "Porter": PorterStemmer(),
    "Lancaster": LancasterStemmer(),
    "Snowball": SnowballStemmer("english"),
    "Regexp": RegexpStemmer("ing$|s$|ed$"),
}

words = ["running", "runs", "runner", "happiness", "relational", "generously"]

print(f"{'Word':12}", *[f"{name:10}" for name in stemmers])
for word in words:
    print(f"{word:12}", *[f"{s.stem(word):10}" for s in stemmers.values()])
