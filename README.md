# NLP Lab Experiments

Short, runnable Python implementations of the 10 experiments in
[`docs/problem-list.md`](docs/problem-list.md).

## Setup

```bash
pip install -r requirements.txt
```

No system tools are required: `exp10_asr.py` converts audio with the ffmpeg
binary bundled inside `imageio-ffmpeg`.

NLTK data is downloaded automatically the first time a script runs (via
`code/common.py`). No manual download step is needed.

## Run an experiment

```bash
cd code
python exp01_tokenization.py
```

| File | Experiment |
|------|------------|
| `exp01_tokenization.py` | Tokenization and stop-word removal |
| `exp02_word_analysis.py` | Word analysis and word generation |
| `exp03_wsd.py` | Word Sense Disambiguation (Lesk) |
| `exp04_stemming.py` | Stemming with four NLTK stemmers |
| `exp05_pos_tagging.py` | POS tagging and word POS lookup |
| `exp06_ngram_smoothing.py` | Morphology, n-grams, add-one smoothing |
| `exp07_hmm_pos.py` | POS ambiguity via transition/emission + Viterbi |
| `exp08_g2p.py` | Grapheme-to-Phoneme conversion |
| `exp09_tts.py` | Text-to-Speech (creates `output.mp3`) |
| `exp10_asr.py` | Speech-to-Text (transcribes `output.mp3`) |

## Notes

- Experiments 1-7 use only NLTK and run fully offline after the first setup.
- Experiment 8 uses `g2p_en`; if it is not installed it falls back to NLTK's
  CMU pronouncing dictionary.
- Experiment 9 uses `gTTS` (needs internet) and falls back to offline
  `pyttsx3` (`output.wav`).
- Experiment 10 uses Google's online recognizer, so it needs internet.
  Run `exp09_tts.py` first to create the audio file.
# NLP
