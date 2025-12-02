# Part-of-Speech Tagging using Baseline and Viterbi Algorithms

This mini-project implements a **Part-of-Speech (POS) tagger** using:

1. A **Baseline Most-Frequent-Tag per Word** model  
2. A **Viterbi-based sequence model** using tag and word/tag statistics

Both models are trained on tagged corpora in the format:

`word1/TAG1 word2/TAG2 ...`

The code supports running on both a **smaller dataset** (`POS.train`, `POS.test`) and a **larger dataset** (`POS.train.large`, `POS.test`).

---

## Overview

The goal is to assign a POS tag to each word in a sentence. The project reads tagged training data, learns:

- **wordGivenTag** counts: how often each (word, tag) pair appears  
- **tagUnigrams**: how often each tag appears  
- **tagBigrams**: how often a tag follows a previous tag (including `<s>` as the start-tag)  
- **wordUnigrams**: the set of all observed words  

Using these statistics, it implements:

- A **baseline tagger** that chooses the most frequent tag for each word (and uses the global most frequent tag for unknown words)
- A **Viterbi tagger** that uses a sequence model over tags with smoothing

Both models report accuracy on the test set and show some examples of wrongly predicted tags.

---

## Files

Typical structure in your POS tagging folder:

- `Viterbi.py`  
  Main script. Contains:
  - `PosTagger` base class
  - `Viterbi` class implementing the Viterbi algorithm
  - `if __name__ == "__main__":` block to run Baseline and Viterbi

- `baseline.py`  
  Contains the `Baseline` class (subclass of `Viterbi.PosTagger`), implementing the most-frequent-tag baseline.

- `POS.train`  
  Training file (smaller dataset).

- `POS.train.large`  
  Training file (larger dataset).

- `POS.test`  
  Test file.

- `README.md`  
  (this file)

- `analysis.md`  
  Detailed analysis of accuracies, errors, and behavior.

The output tagger files are generated automatically by the code.

---

## Data Format

Training and test files are expected to contain one sentence per line, with tokens in the format:

`word1/TAG1 word2/TAG2 word3/TAG3 ...`

The code splits each token on `/` and treats:

- Everything before the last `/` as the **word** (so words containing `/` are still supported)
- The segment after the last `/` as the **tag**

Example token:

- Raw: `Washington/NNP`
- Word: `Washington`
- Tag: `NNP`

---

## Models

### 1. Baseline Tagger

The `Baseline` class:

- Inherits from `Viterbi.PosTagger`
- Uses counts from training to build a mapping from word → {tag: count}
- For each word in test:
  - If the word was seen in training, it chooses the tag with **maximum count** for that word
  - If the word was **not** seen in training, it assigns the **globally most frequent tag** (e.g., `NN`)

Implementation details:

- Unknown words are mapped via a fake tag key: `'UnknownTagForUnknownWord'`
- For true unknown words, the prediction falls back to the most frequent tag (`self.highest_value_key_tagUnigrams`)
- Add-one smoothing is used when probabilities are computed

The predictions are written to an output file and accuracy is printed.

---

### 2. Viterbi Tagger

The `Viterbi` class also inherits from `PosTagger` and uses:

- **Tag unigrams** for P(tag)
- **Tag bigrams** for P(tagᵢ | tagᵢ₋₁) with `<s>` as the start tag
- **wordGivenTag** counts for P(word | tag)
- Add-one smoothing on both emission and transition probabilities

The algorithm roughly does:

- For the first word, for each possible tag:
  - Compute a score combining P(word | tag) and P(tag | `<s>`)
- For later words:
  - For each current tag, look over all possible previous tags and choose the previous tag that maximizes:
    - previous score × P(current tag | previous tag)
  - Multiply with P(word | current tag)
- Keep backpointers (`Score` objects) to reconstruct the best tag sequence
- For unknown words, if the tag key is `'UnknownTagForUnknownWord'`, it falls back to the globally most frequent tag

At the end, it backtracks through the `Score` objects to output the best sequence of tags for the sentence.

---

## How to Run

All commands below are run from the directory containing `Viterbi.py`, `baseline.py`, and the data files.

### 1. Small Dataset and Large Dataset

Train and test Viterbi and Baseline on the smaller dataset:

```bash
python3 Viterbi.py POS.train POS.test

python3 Viterbi.py POS.train.large POS.test