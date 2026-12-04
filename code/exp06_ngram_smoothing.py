"""Experiment 6: Morphological analysis, n-grams and add-one smoothing."""
from collections import Counter

from common import setup
from nltk import ngrams
from nltk.corpus import wordnet as wn

setup()

TEXT = "the cat sat on the mat the cat ate"
tokens = TEXT.split()
V = len(set(tokens))

# 1. Morphological analysis (word -> base form)
print("Morphology:", {w: wn.morphy(w) for w in ["cats", "running", "better"]})

# 2. N-gram generation
for n in (2, 3):
    print(f"{n}-grams:", list(ngrams(tokens, n)))

# 3. Add-one (Laplace) smoothed bigram probabilities
bigrams = list(ngrams(tokens, 2))
counts = Counter(bigrams)
unigrams = Counter(tokens)

print("\nBigram counts and smoothed probabilities:")
for (a, b), count in counts.items():
    p = (count + 1) / (unigrams[a] + V)
    print(f"  {a} {b}: count={count}  P={p:.3f}")
