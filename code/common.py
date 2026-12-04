"""Shared setup: download required NLTK data only if it is missing."""
import nltk

# resource name -> local path used by nltk.data.find()
RESOURCES = {
    "punkt": "tokenizers/punkt",
    "punkt_tab": "tokenizers/punkt_tab",
    "stopwords": "corpora/stopwords",
    "wordnet": "corpora/wordnet",
    "omw-1.4": "corpora/omw-1.4",
    "averaged_perceptron_tagger": "taggers/averaged_perceptron_tagger",
    "averaged_perceptron_tagger_eng": "taggers/averaged_perceptron_tagger_eng",
    "cmudict": "corpora/cmudict",
}


def setup():
    """Make sure every NLTK resource used by the experiments is available."""
    for name, path in RESOURCES.items():
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(name, quiet=True)
