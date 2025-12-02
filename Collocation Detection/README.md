# Collocation Detection using PMI and Chi-Square

This mini-project identifies word collocations from a text corpus using two statistical association measures: **Pointwise Mutual Information (PMI)** and the **Chi-Square Test**. It includes custom parsing, unigram and bigram extraction, frequency counting, and ranking of bigrams based on their statistical strength.

---

## **Overview**

A *collocation* is a pair of words that appear together more frequently than expected by chance.  
This project:

- Reads a raw text file  
- Extracts unigrams and bigrams  
- Computes PMI or Chi-Square for each bigram  
- Ranks and prints the **top 20 bigrams** into `terminalOutputQ2.txt`

The project was implemented without external NLP libraries, using only Python.

---

## **Project Structure**

```
Collocation Detection/
│
├── Collocations.py          # Main program
├── Collocations             # Input dataset (corpus)
├── Collocations.answers     # Written analysis and observations
└── README.md                # Documentation (this file)
```

---

## **How the Program Works**

1. **Token Parsing**  
   A custom `parseWord()` function strips punctuation and normalizes words to lowercase.

2. **Frequency Counting**  
   - Counts unigram frequencies  
   - Counts bigram frequencies  
   - Computes total unigrams and total bigrams  

3. **Statistical Measures**  
   The program computes either:
   - **PMI**  
   - **Chi-Square**  

4. **Ranking**  
   The top 20 bigrams with the highest score (PMI or Chi-Square) are printed.

---

## **Running the Program**

Run **PMI** mode:

```bash
python3 Collocations.py Collocations PMI
```

Run **Chi-Square** mode:

```bash
python3 Collocations.py Collocations chi-square
```

Output is saved to:

```
terminalOutputQ2.txt
```

---

## **Example Output**

### **Top Bigrams (Chi-Square)**

```
multi-spired castle-like: 162053748483.0
ku klux: 162053748483.0
klux klan: 162053748483.0
pained expressions: 162053748483.0
...
```

### **Top Bigrams (PMI)**

```
multi-spired castle-like: 18.75
stockard channing: 18.75
jean-jacques annaud: 18.75
moldy mildewy: 18.75
...
```

Both metrics yield nearly identical rankings.

---

## **Why PMI and Chi-Square Behave Similarly Here**

- Both measures strongly favor **rare bigrams** that appear exclusively with each other.  
- Words like *"ku klux"* or *"klux klan"* occur extremely rarely but only together, inflating their scores.  
- Stopword combinations (e.g., "the a", "the the") appear often independently, giving them **very low** scores.

Thus, rare proper nouns and hyphenated expressions dominate the top rankings.

---

## **Key Observations**

- Top-ranked bigrams are usually **not** true collocations; they are rare word pairs.  
- Bottom-ranked bigrams are mostly stopwords and do not form collocations.  
- True collocations often appear just above the stopword region.  
- Additional filtering (e.g., stopword removal, minimum frequency threshold) would improve accuracy.

---

## **Possible Improvements**

- Apply POS-based filtering (e.g., adjective+noun, noun+noun)
- Remove stopwords before scoring
- Plot PMI vs Chi-Square for comparison
- Add `argparse` to handle command-line arguments more cleanly
- Provide sample results in a Jupyter Notebook

---

## **Author**
Nachiket Kelkar  
