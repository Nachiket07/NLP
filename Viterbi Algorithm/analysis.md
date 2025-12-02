
---

```markdown
# Analysis of Baseline and Viterbi POS Taggers

This document summarizes:

- Completeness of the implementation  
- Accuracy on small and large datasets  
- Error patterns for the Baseline and Viterbi models  
- Ideas for improvement  

---

## 1. Completeness

The implementation is complete and supports both:

1. A **Baseline most-frequent-tag** model  
2. A **Viterbi sequence tagger**

Key points:

- The code reads training and test files of the form:

  `word1/TAG1 word2/TAG2 ...`

- It computes:
  - `wordGivenTagBigrams` – counts of (word, tag)
  - `tagUnigrams` – counts of each tag
  - `tagBigrams` – counts of (tagᵢ, tagᵢ₋₁), including `<s>` as a start tag
  - `wordUnigrams` – set of all unique words

- Both models:
  - Handle unknown words explicitly
  - Apply add-one smoothing in probability calculations
  - Output predictions to `.out` files
  - Print accuracy and some example errors

The same code is reused for both the **small** and **large** training sets, simply by changing the filenames passed on the command line.

---

## 2. Accuracies and Comparison

### Small Dataset (`POS.train` / `POS.test`)

- **Baseline accuracy:** 87.2411769637019 %  
- **Viterbi accuracy:** 88.08785313102523 %  

The Viterbi model gives a modest but consistent improvement over the baseline on the smaller dataset.

---

### Large Dataset (`POS.train.large` / `POS.test`)

- **Baseline accuracy:** 91.99429960600219 %  
- **Viterbi accuracy:** 92.22902171179479 %  

With more training data, both models improve significantly, and Viterbi remains slightly better than the baseline.

---

### Interpretation

- The **Baseline** model is already quite strong because many words tend to appear predominantly with one tag.
- The **Viterbi** model adds sequence-level information via `tagBigrams`, considering how tags follow each other in a sentence.
- The accuracy gains from Viterbi are not huge but **consistent** across both small and large datasets, which is typical when transitioning from a strong baseline to a simple sequence model.

---

## 3. Handling Unknown Words

For words seen in the test set but not in the training set, the code:

1. Uses a special placeholder mapping with `'UnknownTagForUnknownWord': 0`
2. Assigns the **globally most frequent tag** (e.g., `NN`) to such words

The program tracks:

- The total number of unknown words tagged using this strategy  
- How many of these unknown-word predictions were actually correct  

This fallback is simple but effective, and it helps avoid crashes or zero-probability issues in both the baseline and Viterbi implementations.

---

## 4. Error Analysis (Examples)

The code records cases where:

- The word appears in both training and test sets
- But the predicted tag does not match the gold tag

Some examples from the Viterbi model:

1. **Word: `close`**  
   - In the training data, it appears many times as one POS tag (for example, as an adjective `JJ`), but in the test set it may appear as a verb.  
   - Because the training distribution is skewed, the model prefers the dominant tag and gets the rarer usage wrong.

2. **Word: `slump`**  
   - Appears a small number of times as a noun (`NN`) in training.  
   - In the test set, it may appear as a verb (`VB`) instead.  
   - Since the model has never seen that alternate tag in training, it cannot infer the correct tag in test.

3. **Word: `reopen`**  
   - Appears in training mostly as `VB`.  
   - Appears in the test set as `VBP` in at least one case.  
   - Again, because the combination (word, new tag) was not seen during training, the model always favors the tag seen in training.

These examples illustrate a common issue in supervised tagging: even when a word is seen in training, **rare tags for that word** are easily misclassified.

---

## 5. Behavior on Small vs Large Datasets

- On the **small dataset**, both baseline and Viterbi have limited evidence for rare words and rare tags. As a result:
  - Some words are effectively “locked” to their majority tag.
  - The Viterbi model helps by using tag sequence patterns but is still constrained by limited data.

- On the **large dataset**, more examples of each word and tag combination appear:
  - Both models get better estimates of P(tag | word).
  - Tag bigram statistics become more reliable.
  - This leads to a noticeable jump in accuracy for both models, with Viterbi retaining a small edge.

---

## 6. Smoothing

Both the baseline and Viterbi models use **add-one smoothing** (`+1`) in various probability computations, for example:

- Emission-like probabilities P(word | tag)
- Transition-like probabilities P(tagᵢ | tagᵢ₋₁)

This ensures that unseen events do not result in zero probabilities and that the system can still produce predictions for rare words or tag sequences.

While add-one smoothing is simple, it is not always optimal; more advanced smoothing (e.g., Good-Turing, Kneser-Ney, or tag-level backoff) could potentially improve performance further.

---

## 7. Possible Improvements

Some directions that could improve accuracy or robustness:

1. **Morphological Rules for Unknown Words**  
   - Infer tags from word shape or suffixes (e.g., words ending in `-ly` likely to be adverbs, `-ing` as a verb form, etc.).
   - This would especially help for unseen words in `POS.test` that resemble known patterns.

2. **Better Smoothing Techniques**  
   - Use more sophisticated smoothing for tag bigrams and word-tag pairs instead of simple add-one.
   - Consider backing off from word-level to suffix-level models for rare words.

3. **Incorporate Case and Punctuation Information**  
   - Distinguish sentence-initial capitalization and punctuation patterns, which can help disambiguate some tags.

4. **Per-Tag Error Analysis**  
   - Build a confusion matrix to see which tags are often confused (e.g., `NN` vs. `VB`, `JJ` vs. `RB`).
   - This could motivate new feature design.

5. **Alternative Models**  
   - Compare this HMM-style tagger with Logistic Regression, CRF, or neural sequence models for deeper analysis.

---

## 8. Overall Conclusion

- The project successfully implements two classic POS tagging approaches: a strong **memorization baseline** and a **Viterbi-based sequence model**.
- The models:
  - Train correctly on both small and large datasets
  - Handle unknown words gracefully
  - Provide meaningful, interpretable error patterns
- The Viterbi model consistently outperforms the baseline, demonstrating the benefit of modeling tag sequences, even with relatively simple features and smoothing.

This mini-project clearly showcases practical skills in:

- Data parsing and preprocessing  
- Count-based probability estimation  
- Implementation of the Viterbi algorithm  
- Model evaluation and error analysis  
