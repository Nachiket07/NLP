```markdown
# Analytics & Results — Naive Bayes Word Sense Disambiguation (WSD)

This document presents the performance evaluation of the custom Naive Bayes WSD system.  
All results are obtained using **5-fold cross-validation** across six `.wsd` datasets.

---

## Accuracy Summary

### Add-One Smoothing vs α-Scaled Smoothing

| Dataset | Add-One (%) | α-Scaled (%) |
|---------|-------------|--------------|
| plant | 84.01 | 77.37 |
| motion | 39.66 | 86.13 |
| tank | 74.75 | 63.98 |
| crane | 28.42 | 76.84 |
| bass | 9.23 | 89.86 |
| palm | 80.99 | 76.55 |

---

## Interpretation

### 1. Impact of Class Imbalance
Datasets such as **motion**, **crane**, and **bass** contain highly imbalanced sense distributions.  
Example (bass):

- 9 examples for one sense  
- 96 examples for the other sense  

With add-one smoothing, minority-sense recall collapses, causing extremely low accuracy (≈9%).

α-scaled smoothing dramatically improves results by **reducing vocabulary penalty** in the denominator:

- Vocabulary size no longer overwhelms low-frequency senses.
- The majority sense becomes more stable.
- Accuracy increases substantially (e.g., bass jumps from 9% → 89%).

### 2. Balanced Datasets
Datasets like **plant**, **tank**, and **palm** are more balanced.

Here:
- Add-one smoothing performs well
- α-Scaled smoothing may slightly underperform due to reduced contribution from vocabulary diversity

This demonstrates that **no single smoothing method dominates universally**; performance depends on dataset characteristics.

---

## Recall Behavior

### Add-One Smoothing
- Strongly penalizes minority senses  
- Large |V| term dominates denominator  
- Leads to extremely low recall for rare senses  

### α-Scaled Smoothing
- Reduces |V| impact by multiplying vocabulary size by α  
- Prevents zero probabilities without overwhelming the numerator  
- Provides more stable predictions in skewed datasets  

However:
- Minority classes may still suffer if the dataset is extremely imbalanced  
- Accuracy improves, but minority-sense recall may not (a known Naive Bayes limitation)

---

## Key Observations

1. **Class imbalance is the biggest challenge** in WSD for Naive Bayes models.  
2. **α-Scaled smoothing** provides a substantial improvement for skewed datasets.  
3. **Add-one smoothing** remains effective for balanced datasets.  
4. Naive Bayes struggles with minority recall regardless of smoothing method.  
5. Manual k-fold evaluation helps highlight variability across splits.  

---

## Conclusion

The custom WSD system demonstrates:

- Effective Naive Bayes modeling for lexical disambiguation  
- Importance of smoothing choices  
- Sensitivity to dataset distribution  
- Practical use of cross-validation for robust evaluation  

Despite its simplicity, the model reveals the **core strengths and weaknesses** of probabilistic NLP methods when applied to real ambiguous-word datasets.

```
