# Analysis of PMI and Chi-Square for Collocation Detection

This project extracts unigrams and bigrams from a text dataset and ranks bigrams using **Pointwise Mutual Information (PMI)** and the **Chi-Square Test**. After computing both metrics, I compared their outputs to understand how each measure behaves on real text.

---

## **Summary of Observed Results**

Both PMI and Chi-Square produced **almost identical top-20 bigrams**.  
Examples include:

- multi-spired castle-like  
- ku klux  
- klux klan  
- jean-jacques annaud  
- moldy mildewy  

All of these received extremely high PMI and Chi-Square values.

At the bottom of the list, I observed bigrams such as:

- the a  
- the the  

These received extremely low scores under both metrics.

---

## **Why the Metrics Produced Similar Rankings**

PMI and Chi-Square behave similarly when:

1. A bigram appears **very infrequently**  
2. The component words almost **never appear separately**  
3. Expected counts in the contingency table are **very low**

When this happens, both PMI and Chi-Square reward the pair, resulting in:

- Extremely high PMI values  
- Extremely high Chi-Square statistics  

This is why rare proper nouns or hyphenated constructions dominated the results.

---

## **Interpretation of High-Score and Low-Score Bigrams**

### **High Scores**
High PMI / Chi-Square values indicate:

- Strong association  
- Often rare or one-off occurrences  
- Not always true collocations  

Examples like *“ku klux”* appeared only once but exclusively together, which maximizes both metrics.

### **Low Scores**
Low PMI / Chi-Square values typically correspond to:

- Stopword combinations  
- Words that occur frequently but not together  

For example:

```
the a → very low PMI
the the → very low chi-square
```

These are not collocations.

---

## **Takeaways**

- Both PMI and Chi-Square strongly highlight *rare* bigrams, not necessarily meaningful collocations.
- Stopword sequences drop to the bottom of the rankings.
- True collocations often appear somewhere in the middle, not the extreme ends.
- To improve collocation detection, the model needs additional filtering.

---

## **Suggestions for Better Collocation Detection**

- Remove stopwords before forming bigrams  
- Apply a minimum bigram-frequency threshold  
- Use POS patterns (e.g., adjective+noun)  
- Combine PMI/Chi-square with lexical filtering  

---

## **Conclusion**

The implementation works correctly and the behavior of the results matches theoretical expectations for PMI and Chi-Square. Both measures are useful but require additional constraints to extract linguistically meaningful collocations. This project demonstrates a full pipeline from parsing → frequency counting → statistical scoring → ranking.
