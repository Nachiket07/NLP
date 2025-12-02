```markdown
# Naive Bayes Word Sense Disambiguation (WSD)

This mini-project implements Word Sense Disambiguation using a fully custom Naive Bayes classifier written from scratch.  
It includes manual dataset parsing, optional stop-word filtering, two smoothing variants, and a complete K-Fold Cross-Validation pipeline.  
No external NLP/ML libraries are used.

---

## Project Structure

    Word Sentence Disambiguation/
        WSD.py
        plant.wsd
        motion.wsd
        tank.wsd
        crane.wsd
        bass.wsd
        palm.wsd
        README.md
        analytics.md

---

## Features

### Custom Naive Bayes Classifier
- Learns P(word | sense) and P(sense) manually from data.
- Uses log-probabilities for stability.
- Supports:
  - Add-one smoothing
  - α-scaled smoothing (reduces vocabulary penalty)

### K-Fold Cross-Validation
- Implemented manually using deep copies of the model.
- Computes:
  - Accuracy per fold
  - Per-sense recall per fold
- Saves `.out` files containing predictions for each fold.

### Custom Dataset Parser
- Processes SENSEVAL-style `.wsd` files.
- Extracts instance IDs, gold senses, and context sentences.
- Removes `<head>` tags.
- Tokenizes text manually.
- Strips punctuation without external libraries.
- Optional stop-word removal.

### Evaluation Tools
- Fold-by-fold accuracy
- Per-sense recall
- Wrong-prediction sampler
- Output writer for `.out` files

---

## How the System Works

### 1. Parsing
The parser reads `.wsd` files, identifies `<answer>` entries for gold senses, removes `<head>` tags, tokenizes text, strips punctuation, and optionally filters stop-words.  
It returns:
- `sence`
- `sentence`
- `instanceId`
- `senceId`

### 2. Training
The model counts:
- occurrences per sense  
- occurrences of each word per sense  

Using these counts, it computes:
- log P(sense)
- log P(word | sense) with smoothing

### 3. Prediction
For each sentence, the model computes:

    log P(sense) + Σ log P(word | sense)

and picks the highest-scoring sense.

### 4. K-Fold Cross-Validation
Each fold:
- trains on k-1 partitions  
- tests on remaining partition  
- records accuracy and recall  

All folds are averaged at the end.

---

## Running the Program

### Command

    python3 WSD.py <datafile.wsd> [filter_stopwords] [debug] [use_alpha]

### Arguments

| Argument | Description |
|---------|-------------|
| `<datafile.wsd>` | Input dataset (.wsd file) |
| `filter_stopwords` | `true` to enable stop-word removal |
| `debug` | `true` for detailed logs |
| `use_alpha` | `true` for α-scaled smoothing |

### Examples

    python3 WSD.py plant.wsd
    python3 WSD.py plant.wsd true
    python3 WSD.py plant.wsd true true
    python3 WSD.py plant.wsd true false true

Outputs:
- fold accuracies  
- fold recall  
- average accuracy  
- misclassification samples  
- `<dataset>.out` file  

---

## Skills Demonstrated
- Manual ML implementation  
- Log-probability modeling  
- Smoothing strategy design  
- K-Fold validation without libraries  
- NLP dataset parsing  
- Tokenization & punctuation handling  
- Clean functional Python  

---

## Author
**Nachiket Kelkar**
```
