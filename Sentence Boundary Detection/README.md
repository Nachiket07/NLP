# Sentence Boundary Detection using Decision Trees

This mini-project implements a Sentence Boundary Detection (SBD) system that decides whether a period "." marks the end of a sentence (**EOS**) or not (**NEOS**). The model is a `DecisionTreeClassifier` from scikit-learn, trained on manually engineered features based on the words around the period.

The project runs several experiments with different feature subsets and saves the predicted labels for each setting.

---

## Overview

Given a dataset where each line corresponds to a candidate period, the goal is to classify each instance as:

- `EOS`  – the period marks the end of a sentence  
- `NEOS` – the period does not mark the end of a sentence (for example, periods in abbreviations such as "U.S.A.")

The program:

1. Extracts lexical and frequency-based features from the left and right words around the period.
2. Nominally encodes the words so they can be used by the decision tree.
3. Trains a `DecisionTreeClassifier` on the training file.
4. Evaluates accuracy on the test file.
5. Writes predicted labels into separate `.out` files for five different feature configurations.

---

## Dataset Format

The training and test files are expected to be named something like:

- `SBD.train`
- `SBD.test`

Each line in these files has the form:

`<ID> <TOKEN> <LABEL>`

Where:

- `<ID>`    – a unique identifier for the instance  
- `<TOKEN>` – a token containing one or more periods "."  
- `<LABEL>` – either `EOS` or `NEOS`  

The program assumes that each line corresponds to one potential sentence boundary context.

---

## Features

The code extracts a total of 9 features.

### Core Features (1–5)

1. **Left Word (L)**  
   The closest word to the left of the period, after cleaning (punctuation removed, alphanumeric retained).

2. **Right Word (R)**  
   The closest word to the right of the period, after cleaning.

3. **Length of L < 4** (binary)  
   Value is `1` if the length of the left word is less than 4 characters, otherwise `0`.

4. **Is L a Number** (binary)  
   Value is `1` if the left word consists only of digits, otherwise `0`.

5. **Is R Capitalized** (binary)  
   Value is `1` if the first character of the right word is an uppercase letter (A–Z), otherwise `0`.

The left and right words are later nominally encoded into integer IDs using dictionaries:

- `nominalEncoderLeft`
- `nominalEncoderRight`

---

### New Features (6–9)

These features are based on counts collected from the training data.

6. **Frequency of R at EOS**  
   How many times the right word appears after an EOS in the training data.

7. **Frequency of L at EOS**  
   How many times the left word appears before an EOS in the training data.

8. **Frequency of R at NEOS**  
   How many times the right word appears after a NEOS in the training data.

9. **Frequency of L at NEOS**  
   How many times the left word appears before a NEOS in the training data.

All four frequency-based features are kept **case-sensitive**, because capitalization patterns help distinguish sentence-initial words and abbreviations.

---

## Experimental Settings (Cases 1–5)

The program automatically runs five configurations:

1. **Case 1:** Only the 5 core features (1–5)  
2. **Case 2:** 3 new features (6–8)  
3. **Case 3:** All 4 new features (6–9)  
4. **Case 4:** 5 core features + 3 new features (1–5 and 6–8)  
5. **Case 5:** All 9 features (1–9)

For each case, the program:

- Trains a decision tree  
- Prints the decision tree structure (rules)  
- Computes test accuracy  
- Writes predictions to `SBD.test.out.caseX` (X = 1, 2, 3, 4, 5)

All terminal output is redirected to `terminalOutputQ1.txt`.

---

## How to Run

From the directory containing `SBD.py`, `SBD.train`, and `SBD.test`, run:

    python3 SBD.py SBD.train SBD.test

This will generate:

- `terminalOutputQ1.txt` – full log, including tree structures and accuracies  
- `SBD.test.out.case1`  
- `SBD.test.out.case2`  
- `SBD.test.out.case3`  
- `SBD.test.out.case4`  
- `SBD.test.out.case5`  

Each `SBD.test.out.caseX` file has lines of the form:

`<ID> <TOKEN> <PREDICTED_LABEL>`

---

## Accuracy (Observed)

The observed accuracies for each case are:

- **Case 1 (5 core features):** 96.79%  
- **Case 2 (3 new features):** 71.14%  
- **Case 3 (4 new features):** 62.93%  
- **Case 4 (5 core + 3 new features):** 71.45%  
- **Case 5 (all 9 features):** 62.84%  

On this dataset, the 5 core features alone perform the best.

---

## Dependencies

- Python 3  
- `scikit-learn`

You can install scikit-learn with:

    pip install scikit-learn

The program uses only:

- `sklearn.tree.DecisionTreeClassifier`
- `sklearn.tree.export_text`
- Standard libraries: `sys`, `os`

No pandas or numpy are required.

---

## Possible Extensions

- Add confusion matrices, precision, recall, and F1 scores  
- Plot feature importances or tree depth  
- Compare against other models (e.g., Logistic Regression, Random Forest)  
- Incorporate abbreviation lists or character-level features  
- Wrap the experiments in a Jupyter notebook for interactive exploration  

---

## Author

Nachiket Kelkar
