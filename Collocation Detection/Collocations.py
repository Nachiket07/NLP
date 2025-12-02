#Q2
import sys, os, math
from itertools import islice

def displayTopTwentyValues(dictionary):
    # referred the sorting mechanism from below article
    #https://www.geeksforgeeks.org/python/sort-dictionary-by-value-python-descending/
    output = sorted(dictionary.items(), key=lambda item: item[1], reverse=True)
    return  dict(islice(output, 20))
    #return  dict(output)

def chiSquare(unigrams, bigrams, totalBigrams, totalUnigrams):
    chiSquareValues = dict()
    printOnec = True
    for bigram in bigrams:
        words = bigram.split()
        if len(words) != 2:
            print("Invalid bigram:", bigram)
            continue
        O = [] # Observed values
        O.append(bigrams[bigram]) # firstword = word[0], secondword = word[1]
        O.append(unigrams[words[1]] - bigrams[bigram]) # secondword = word[1], firstword != word[0]
        O.append(unigrams[words[0]] - bigrams[bigram]) # firstword = word[0], secondword != word[1]
        #O.append(secondWordInBigram[words[1]] - bigrams[bigram]) # secondword = word[1], firstword != word[0]
        #O.append(firstWordInBigram[words[0]] - bigrams[bigram]) # firstword = word[0], secondword != word[1]
        
        O.append(totalBigrams - (O[0] + O[1] + O[2])) # firstword != word[0], secondword != word[1]
        
        E = [] # Expected values
        E.append(((O[0] + O[2]) * (O[0] + O[1])) / totalBigrams) #firstword = word[0], secondword = word[1]
        #E.append((unigrams[words[0]] * unigrams[words[1]]) / totalBigrams) #firstword = word[0], secondword = word[1]
        E.append( (O[1] + O[3]) * (O[0] + O[1]) / totalBigrams) # secondword = word[1], firstword != word[0]   
        #E.append((O[1] +O[3]) * unigrams[words[1]]/ totalBigrams) # secondword = word[1], firstword != word[0]
        E.append( (O[0] + O[2]) * (O[2] + O[3]) / totalBigrams) # firstword = word[0], secondword != word[1]
        #E.append((unigrams[words[0]]) * (O[2] + O[3]) / totalBigrams) # firstword = word[0], secondword != word[1]
        E.append((O[1] + O[3]) * (O[0] + O[2]) / totalBigrams) # firstword != word[0], secondword != word[1]

        #if printOnec:
        #    print("For bigram:", bigram)
        #    print("Observed values are:", O)
        #    print("Expected values are:", E)
        #    print("totalBigrams:", totalBigrams)
        #    print("total Unigrams:", totalUnigrams)
        #    print("unigrams[word0]:", unigrams[words[0]])
        #    print("unigrams[word1]:", unigrams[words[1]])
        #    printOnec = False

        chiSquareValue = 0
        for i in range(4):
            chiSquareValue += ((O[i] - E[i]) ** 2) / E[i]
        chiSquareValues[bigram] = chiSquareValue
    return displayTopTwentyValues(chiSquareValues)
    
def PMI(unigrams, bigrams, totalBigrams, totalUnigrams):
    PMIValues = dict()
    for bigram in bigrams:
        words = bigram.split()
        if len(words) != 2:
            print("Invalid bigram:", bigram)
            continue
        PMIValues[bigram] = math.log2( (bigrams[bigram]/totalBigrams) / (unigrams[words[0]]/totalUnigrams * unigrams[words[1]]/totalUnigrams) )
        # when calculating individual probabilities, I am  using totalunigrams as denominator
        # when calculating bigram probability, I am using totalbigrams as denominator
    return displayTopTwentyValues(PMIValues)

    

def parseWord(word):
    parsedWord = ''
    leftIndex = 0
    #print("Word was", word)
    for character in word:
        if not ((ord(character) >= 65 and ord(character) <= 90) or (ord(character) >= 97 and ord(character) <= 122) or (ord(character) >= 48 and ord(character) <= 57) ):
            leftIndex += 1
        else:
            break
    rightIndex = len(word) - 1
    for character in reversed(word):
        if not ( (ord(character) >= 65 and ord(character) <= 90) or (ord(character) >= 97 and ord(character) <= 122) or (ord(character) >= 48 and ord(character) <= 57) ):
            rightIndex -= 1
        else:
            break
    if rightIndex >= leftIndex:
        parsedWord = word[leftIndex:rightIndex+1]
    #print("Parsed word is", parsedWord.lower())
    return parsedWord.lower()

def main(CollocationsFile):
    unigrams = dict()
    bigrams = dict()

    firstWordInBigram = dict()
    secondWordInBigram = dict()   
    
    totalBigrams = 0
    totalUnigrams = 0
    lines = CollocationsFile.readlines()
    for line in lines:
        words = line.strip().split()
        words = [parseWord(word) for word in words if parseWord(word) != '']
        if len(words) > 0:
            totalUnigrams += len(words)
            if words[0] in unigrams:
                unigrams[words[0]] += 1
            else:
                unigrams[words[0]] = 1

        wordIndex = 0
        while wordIndex < len(words) - 1:
            word1 = words[wordIndex]
            word2 = words[wordIndex + 1]
            #if word1 in unigrams:
            #    unigrams[word1] += 1
            #else:
            #    unigrams[word1] = 1
            if word2 in unigrams:
                unigrams[word2] += 1
            else:
                unigrams[word2] = 1
            bigram = word1 + ' ' + word2
            if bigram in bigrams:
                bigrams[bigram] += 1
            else:
                bigrams[bigram] = 1

            wordIndex += 1
            totalBigrams += 1
    with open(os.path.join(os.getcwd(), "terminalOutputQ2.txt"), 'w') as terminalOutput: 
        sys.stdout = terminalOutput   
        if sys.argv[2] == "chi-square":
            topTwentyAnswers = chiSquare(unigrams, bigrams, totalBigrams, totalUnigrams)
            print("Top Twenty Bigrams based on Chi-Square values are:\n")
            for bigram in topTwentyAnswers:
                print(f"{bigram}: {topTwentyAnswers[bigram]}")
        elif sys.argv[2] == "PMI":
            topTwentyAnswers = PMI(unigrams, bigrams, totalBigrams, totalUnigrams)
            print("Top Twenty Bigrams based on PMI values are:\n")
            for bigram in topTwentyAnswers:
                print(f"{bigram}: {topTwentyAnswers[bigram]}")
        
        

if __name__ == "__main__":
    with open(os.path.join(os.getcwd(), sys.argv[1]), 'r') as CollocationsFile:
        main(CollocationsFile)