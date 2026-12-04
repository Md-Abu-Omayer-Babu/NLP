"""Experiment 8: Grapheme-to-Phoneme (G2P) conversion."""
from common import setup

setup()

try:
    from g2p_en import G2p

    g2p = G2p()

    def to_phonemes(word):
        return " ".join(p for p in g2p(word) if p != " ")

except ImportError:  # fallback to the CMU pronouncing dictionary
    from nltk.corpus import cmudict

    cmu = cmudict.dict()

    def to_phonemes(word):
        return " ".join(cmu.get(word.lower(), [["<unknown>"]])[0])


for word in ["hello", "natural", "language", "processing"]:
    print(f"{word:12} -> {to_phonemes(word)}")
