"""Experiment 2: Word analysis (root + affixes) and word generation."""
from common import setup
from nltk.stem import PorterStemmer, WordNetLemmatizer

setup()

PREFIXES = ("un", "re", "pre", "dis", "mis")
SUFFIXES = ("ing", "ed", "er", "ness", "ly", "s")


def analyze(word):
    """Split a word into prefix, root and suffix."""
    w = word.lower()
    prefix = next((p for p in PREFIXES if w.startswith(p) and len(w) > len(p) + 2), "")
    rest = w[len(prefix):]
    suffix = next((s for s in SUFFIXES if rest.endswith(s) and len(rest) > len(s) + 1), "")
    root = rest[: len(rest) - len(suffix)] if suffix else rest
    return prefix or "-", root, suffix or "-"


def generate(root):
    """Create new words from a root using prefixes and suffixes."""
    return [p + root for p in PREFIXES] + [root + s for s in SUFFIXES]


stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

for word in ["unhappiness", "replaying", "disconnected"]:
    prefix, root, suffix = analyze(word)
    pos = "v" if word.endswith(("ing", "ed")) else "n"
    print(f"{word:14} prefix={prefix:4} root={root:10} suffix={suffix:4} "
          f"stem={stemmer.stem(word):10} lemma={lemmatizer.lemmatize(word, pos)}")

print("\nWords generated from 'play':", generate("play"))
