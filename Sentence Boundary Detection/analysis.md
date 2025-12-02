# Analysis of Sentence Boundary Detection Experiments

This document summarizes the feature design, completeness of the implementation, and the results of the five experimental cases run with the decision tree classifier.

---

## New Feature Descriptions

In addition to the 5 core features, I designed 4 new frequency-based features that try to capture how likely certain words are to appear near real sentence boundaries.

### New Feature 1: Frequency of R at EOS

Definition: How many times the right word (R) appears after an EOS in the training data.

Intuition: Some words are very common at the beginning of sentences (for example, “The”, “In”, “However”). If a word frequently appears after a true sentence boundary, this increases the chance that a nearby period actually ends a sentence.

---

### New Feature 2: Frequency of L at EOS

Definition: How many times the left word (L) appears before an EOS in the training data.

Intuition: Some words are more likely to end a sentence than others (for example, certain verbs or sentence-final nouns). If a word often occurs just before a true EOS, this may signal that the current period ends a sentence.

---

### New Feature 3: Frequency of R at NEOS

Definition: How many times the right word (R) appears after a NEOS in the training data.

Intuition: Just as some words frequently start sentences, others almost never do. If a word appears mostly after non-ending periods (for example, in abbreviations or decimal numbers), then the current period is likely not an EOS.

---

### New Feature 4: Frequency of L at NEOS

Definition: How many times the left word (L) appears before a NEOS in the training data.

Intuition: Some words may strongly prefer non-final positions and often appear before a period that does not end a sentence (for example, abbreviations like “U.S.A.”). If the left word frequently appears in NEOS contexts, this suggests that the period may be part of an abbreviation rather than a sentence boundary.

---

### Case Sensitivity

All four frequency-based features are kept case-sensitive. This is important because:

- Sentence-initial words are usually capitalized.  
- Abbreviations often have their own capitalization patterns.  
- Distinguishing `Word` from `word` can help the model detect EOS vs NEOS more accurately.

---

## Completeness of the Program

The program is complete and meets the assignment requirements:

- It parses both training and test files.  
- It extracts all 5 core features and 4 additional frequency-based features.  
- It nominally encodes the left and right words for use in the decision tree.  
- It builds and trains a `DecisionTreeClassifier` from scikit-learn.  
- It runs five different feature configurations (Cases 1–5).  
- For each case, it:
  - Prints the decision tree (in text form).  
  - Computes accuracy on the test file.  
  - Writes predictions to `SBD.test.out.caseX`.  
- All terminal output is redirected to `terminalOutputQ1.txt`.

The implementation uses only:

- `sklearn.tree.DecisionTreeClassifier`  
- `sklearn.tree.export_text`  
- Core Python libraries: `sys`, `os`  

No pandas or numpy are required.

---

## Accuracy Results

Observed accuracies for each case:

- Case 1 (5 core features): 96.79%  
- Case 2 (3 new features): 71.14%  
- Case 3 (4 new features): 62.93%  
- Case 4 (5 core + 3 new features): 71.45%  
- Case 5 (all 9 features): 62.84%  

### Interpretation

- The 5 core features alone (Case 1) perform the best, achieving almost 97% accuracy.  
- Using only the new features (Cases 2 and 3) leads to a significant drop in accuracy.  
- Adding new features on top of the core ones (Cases 4 and 5) does not improve performance and can actually reduce it.

This suggests that the original core features are very strong for this dataset, and the new features are not adding much useful information, at least in combination with this decision tree model.

---

## Comments on the Features and Cases

### Case 1 – Core Features Only

- The most important feature is Feature 3: Length of L < 4.  
- The decision tree starts with a split:

      |--- Length of L < 4 <= 0.50
      ...
      |--- Length of L < 4 >  0.50

- Short left words (length < 4) often correspond to abbreviations like “U.S.A.” where the final period is NEOS.  
- This makes the length condition a strong signal for the model.

---

### Case 2 – 3 New Features (6, 7, 8)

- The most important feature is Frequency of R at EOS (New Feature 1).  
- The root of the tree is:

      |--- Frequency of R at EOS <= 0.50
      |   |--- class: NEOS
      |--- Frequency of R at EOS >  0.50

- Interpretation:
  - If the right word rarely or never appears after EOS in training, the model tends to classify as NEOS.  
  - If the right word frequently appears after EOS, the instance is more likely to be EOS.  

This confirms the intuition that some words start sentences more often than others.

---

### Case 3 – All 4 New Features (6–9)

- The root feature is Frequency of L at NEOS (New Feature 4).  
- The tree begins with:

      |--- Frequency of L at NEOS <= 1.50
      ...
      |--- Frequency of L at NEOS >  1.50

- Interpretation:
  - If the left word almost never appears before NEOS, other features are consulted.  
  - If it often appears before NEOS, this strongly suggests a non-final period (for example, an abbreviation).

Among the new features alone, Feature 4 appears the most informative, but the overall accuracy is still lower than with the core feature set.

---

### Case 4 – 5 Core + 3 New Features (6–8)

- The most important feature again is Frequency of R at EOS.  
- The tree is similar to Case 2:

      |--- Frequency of R at EOS <= 0.50
      |   |--- class: NEOS
      |--- Frequency of R at EOS >  0.50

Even when combined with the 5 core features, this feature has the highest information gain for this configuration.

---

### Case 5 – All 9 Features

- The dominant feature is Frequency of L at NEOS (New Feature 4), similar to Case 3:

      |--- Frequency of L at NEOS <= 1.50
      ...
      |--- Frequency of L at NEOS >  1.50

While this feature is influential in the tree, the overall accuracy is the worst among all cases. This suggests that adding too many correlated or noisy features can cause the decision tree to overfit or focus on less reliable signals.

---

## Overall Conclusions

- The original 5 core features provide the strongest performance for this dataset.  
- Frequency-based features capture interesting patterns, but by themselves they are not sufficient to match the performance of the core features.  
- Among the new features:
  - Frequency of R at EOS (New Feature 1) is consistently important.
  - Frequency of L at NEOS (New Feature 4) also becomes dominant in some experiments.
- Combining all features does not necessarily lead to better performance with a decision tree; model complexity and feature interactions matter.

This project demonstrates a complete SBD pipeline with custom features, multiple experimental setups, and interpretable decision trees, showcasing both feature engineering and model analysis skills.
