"""Experiment 7: Resolve POS ambiguity with transition and emission probabilities."""
import math
from collections import Counter, defaultdict

# Tiny tagged corpus: each sentence is a list of (word, tag).
CORPUS = [
    [("the", "DET"), ("cat", "N"), ("sees", "V"), ("the", "DET"), ("dog", "N")],
    [("the", "DET"), ("dog", "N"), ("sees", "V"), ("the", "DET"), ("cat", "N")],
    [("a", "DET"), ("cat", "N"), ("chases", "V"), ("a", "DET"), ("dog", "N")],
    [("the", "DET"), ("dog", "N"), ("chases", "V"), ("the", "DET"), ("cat", "N")],
]

TAGS = sorted({tag for sent in CORPUS for _, tag in sent})
VOCAB = sorted({word for sent in CORPUS for word, _ in sent})
V = len(VOCAB)

start = Counter()
trans = defaultdict(Counter)
emit = defaultdict(Counter)
for sent in CORPUS:
    start[sent[0][1]] += 1
    for (_, tag), (_, next_tag) in zip(sent, sent[1:]):
        trans[tag][next_tag] += 1
    for word, tag in sent:
        emit[tag][word] += 1


def p_start(tag):
    return (start[tag] + 1) / (len(CORPUS) + len(TAGS))


def p_trans(prev, tag):
    return (trans[prev][tag] + 1) / (sum(trans[prev].values()) + len(TAGS))


def p_emit(tag, word):
    return (emit[tag][word] + 1) / (sum(emit[tag].values()) + V)


def viterbi(words):
    """Return the most likely tag sequence for the given words."""
    dp = [{} for _ in words]
    back = [{} for _ in words]
    for tag in TAGS:
        dp[0][tag] = math.log(p_start(tag)) + math.log(p_emit(tag, words[0]))
    for i in range(1, len(words)):
        for tag in TAGS:
            best, arg = max((dp[i - 1][prev] + math.log(p_trans(prev, tag)), prev)
                            for prev in TAGS)
            dp[i][tag] = best + math.log(p_emit(tag, words[i]))
            back[i][tag] = arg
    last = max(dp[-1], key=dp[-1].get)
    path = [last]
    for i in range(len(words) - 1, 0, -1):
        path.append(back[i][path[-1]])
    return list(reversed(path))


print("Transition P(DET -> N):", round(p_trans("DET", "N"), 3))
print("Emission   P(N | 'dog'):", round(p_emit("N", "dog"), 3))

sentence = ["the", "dog", "sees", "the", "cat"]
print("\nSentence:", " ".join(sentence))
print("Best tags:", list(zip(sentence, viterbi(sentence))))
