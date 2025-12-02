import os, sys, math
import baseline

#Unigrams and bigrams here are counts.
class PosTagger:
    def __init__(self, wordGivenTagBigrams, tagUnigrams, tagBigrams, wordUnigrams):
        self.wordGivenTagBigrams = wordGivenTagBigrams
        self.tagUnigrams = tagUnigrams
        self.tagBigrams = tagBigrams
        self.wordUnigrams = wordUnigrams
        self.totalUniqueWords = len(self.wordUnigrams)


    def training(self, lines):
        for line in lines:
            wordsAndTags = line.split(" ")
            prevTag = "<s>"
            self.tagUnigrams[prevTag] = self.tagUnigrams.get(prevTag, 0) + 1 # starting tag counting as said before.
            for wordNo, wordAndTag in enumerate(wordsAndTags):
                #print(wordAndTag, "Testing wordAndTag")
                if wordNo == len(wordsAndTags) - 1:
                    pass
                    #print(wordAndTag, "Last wordAndTag in the line.")
                if wordAndTag.strip() == "":
                    continue
                word = "/".join(wordAndTag.split("/")[:-1])
                tag = wordAndTag.split("/")[-1]
                #word = ("/".join(wordAndTag.split("/")[:-1])).lower()
                #tag = (wordAndTag.split("/")[-1]).lower()
                if word and tag:
                    #wordGivenTagBigrams[word][tag] = wordGivenTagBigrams.get(word, {}).get(tag, 0) + 1
                    if self.wordGivenTagBigrams.get(word) is None:
                        self.wordGivenTagBigrams[word] = {}
                        self.wordGivenTagBigrams[word][tag] = 1
                    else:
                        self.wordGivenTagBigrams[word][tag] = self.wordGivenTagBigrams.get(word, {}).get(tag, 0) + 1
                    self.tagUnigrams[tag] = self.tagUnigrams.get(tag, 0) + 1
                    #tagBigrams[tag][prevTag] = tagBigrams.get(tag, {}).get(prevTag, 0) + 1
                    if self.tagBigrams.get(tag) is None:
                        self.tagBigrams[tag] = {}
                        self.tagBigrams[tag][prevTag] = 1
                    else:
                        self.tagBigrams[tag][prevTag] = self.tagBigrams.get(tag, {}).get(prevTag, 0) + 1
                    prevTag = tag
                
                    self.wordUnigrams.add(word)
                    #totalUniqueWords = len(wordUnigrams)
                    #word_tag = tag+word #word given a tag

                    #wordGivenTagBigrams[word_tag] = wordGivenTagBigrams.get(word_tag, 0) + 1
                    #tagUnigrams[tag] = tagUnigrams.get(tag, 0) + 1
                    #tagBigram = tag+prevTag #tag given previous tag
                    #tagBigrams[tagBigram] = tagBigrams.get(tagBigram, 0) + 1
                    #prevTag = tag
                else:
                    #print(f"Skipping wordAndTag {wordAndTag} due to curation issue.")
                    pass
        highest_value_key_tagUnigrams = max(self.tagUnigrams, key=self.tagUnigrams.get)
        self.highest_value_key_tagUnigrams = highest_value_key_tagUnigrams
        print("Key and values of Tag that couured the most thru the dataset are: ",highest_value_key_tagUnigrams, self.tagUnigrams[highest_value_key_tagUnigrams])
        print("Highest counts for word given tag bigrams", self.wordGivenTagBigrams[","][","]) # Got these two results already by executing a different logic so, directly hardcoding here.
        #print("Highest counts for tag bigrams", tagBigrams["NN"]["DT"])
        #print("Highest counts for tag bigrams", self.tagBigrams["nn"]["dt"])
        #totalUniqueWords = len(wordUnigrams)
        #print("Total lines in the trainset are ", tagUnigrams.get('<s>'))
        #print(f"Total unique tags found: {len(tagUnigrams)}")
        #print(f"Total unique word-tag pairs found: {len(wordGivenTagBigrams)}")
        #print(f"Total unique tag-tag pairs found: {len(tagBigrams)}")
        #highest_value_key_tagUnigrams = max(tagUnigrams, key=tagUnigrams.get)
        #highest_value_key_wordGivenTagBigrams = max(wordGivenTagBigrams, key=wordGivenTagBigrams.get)
        #highest_value_key_tagBigrams = max(tagBigrams, key=tagBigrams.get)
        #print(f"Most frequent tag is '{highest_value_key_tagUnigrams}' with count {tagUnigrams[highest_value_key_tagUnigrams]}")
        #print(f"Most frequent word-tag pair is '{highest_value_key_wordGivenTagBigrams}' with count {wordGivenTagBigrams[highest_value_key_wordGivenTagBigrams]}") 
        #print(f"Most frequent tag-tag pair is '{highest_value_key_tagBigrams}' with count {tagBigrams[highest_value_key_tagBigrams]}")  

    class Score:
        def __init__(self, position, score, backpointer, tag):
            self.position = position
            self.backpointer = backpointer
            self.score = score
            self.tag = tag
    
    def fileWriter(self, content, algoname):
        with open(os.path.join(os.getcwd(), sys.argv[1] + "_" + sys.argv[2] + "_" + algoname + ".out"), 'w') as outFile:
            outFile.write(content)


    def testAndValidate():
        print("Implement it for baseline and also for viterbi via overriding.")
    

class Viterbi(PosTagger):
    def __init__(self, wordGivenTagBigrams, tagUnigrams, tagBigrams, wordUnigrams):
        super().__init__(wordGivenTagBigrams, tagUnigrams, tagBigrams, wordUnigrams)

    # Think of smoothing, tag/provtag, word/tag and tag/<s>
    def testAndValidate(self, lines):
        totalUniqueWords = len(self.wordUnigrams)
        print(len(self.tagUnigrams), "Total unique tags calculated in training phase.")
        print(totalUniqueWords, "Total unique words calculated in training phase.")
        outputFile = ""
        correctPredictions = 0
        totalPredictions = 0
        unknownWordsTaggedToMostCommonTag = 0
        unknownWordsTaggedToMostCommonTagPredictedCorrectly = 0

        wrongTagPredictionsGivenWord = {}
        for lineNo, line in enumerate(lines):
            #print("Processing line number ", lineNo + 1)
            wordAndTags = line.split(" ")
            prevWord = "<s>"
            #prevScores = {}
            Scores = {}


            for wordAndTagIndex, wordAndTag in enumerate(wordAndTags[:-1]):
                #word, tag = getWordAndTag(wordAndTag)
                #word = ("/".join(wordAndTag.split("/")[:-1])).lower()
                #tag = (wordAndTag.split("/")[-1]).lower()
                word = "/".join(wordAndTag.split("/")[:-1])
                tag = wordAndTag.split("/")[-1]
                
                #word = word.lower()
                if word and tag:
                    maxScorePointerLast = self.Score(-1, -math.inf, None, "")
                    if wordAndTagIndex == 0:
                        #prevScores = {}
                        #scores = {}
                        possibleTags = self.wordGivenTagBigrams.get(word, {'UnknownTagForUnknownWord': 0})
                        for possibleTag in possibleTags.keys():
                            #score = (possibleTags.get(word, 0) + 1) / (tagUnigrams.get(possibleTag, 0) + totalUniqueWords) * ((tagBigrams.get(possibleTag, {'UnknownTagForUnknownWord': 0}).get("<s>", 0) + 1) / (tagUnigrams.get("<s>", 0) + len(tagUnigrams)))
                            score = ( ( (possibleTags.get(possibleTag, 0) + 1)/ (self.tagUnigrams.get(possibleTag, 0) + totalUniqueWords) ) * ( (self.tagBigrams.get(possibleTag, {'UnknownTagForUnknownWord': 0}).get("<s>", 0) + 1 ) / (self.tagUnigrams.get("<s>", 0) + len(self.tagUnigrams)) ) )
                            if Scores.get(possibleTag) is None:
                                Scores[possibleTag] = {}
                            Scores[possibleTag][wordAndTagIndex] = self.Score(wordAndTagIndex, score, None, possibleTag)
                            #print("Initial Scores values are ", Scores[possibleTag][wordAndTagIndex].position, Scores[possibleTag][wordAndTagIndex].score, Scores[possibleTag][wordAndTagIndex].tag)
                            if score > maxScorePointerLast.score:
                                maxScorePointerLast = Scores[possibleTag][wordAndTagIndex]
                        prevWord = word
                    else:
                        #scores = {}
                        #maxScorePointerLast = Score(-1, -math.inf, None, "")
                        possibleTags = self.wordGivenTagBigrams.get(word, {'UnknownTagForUnknownWord': 0})
                        for possibleTag in possibleTags.keys():
                            #print("Evaluating possibleTag ", possibleTag, " for word ", word)
                            maxScorePointerForThePossibleTag = self.Score(-1, -math.inf, None, "")
                            #transitionProb = ((possibleTags.get(word, 0) + 1) / (tagUnigrams.get(possibleTag, 0) + totalUniqueWords))
                            transitionProb = (possibleTags.get(possibleTag, 0) + 1) / (self.tagUnigrams.get(possibleTag, 0) + totalUniqueWords)
                            prevTags = self.wordGivenTagBigrams.get(prevWord, {'UnknownTagForUnknownWord': 0})
                            for prevTag in prevTags.keys():
                                #print("\t  Considering prevTag ", prevTag, " for previous word ", prevWord)
                                emissionProb = (Scores[prevTag][wordAndTagIndex - 1].score) * ( (self.tagBigrams.get(possibleTag, {'UnknownTagForUnknownWord': 0}).get(prevTag, 0) + 1) / (self.tagUnigrams.get(prevTag, 0) +len(self.tagUnigrams) ) )
                                if emissionProb > maxScorePointerForThePossibleTag.score:
                                    maxScorePointerForThePossibleTag = Scores[prevTag][wordAndTagIndex - 1]
                            if Scores.get(possibleTag) is None:
                                Scores[possibleTag] = {}
                            Scores[possibleTag][wordAndTagIndex] = self.Score(wordAndTagIndex, transitionProb * emissionProb, maxScorePointerForThePossibleTag, possibleTag)
                            #print("maxScorePointerForThePossibleTag values are ", maxScorePointerForThePossibleTag.position, maxScorePointerForThePossibleTag.score, maxScorePointerForThePossibleTag.tag)
                            if transitionProb * emissionProb > maxScorePointerLast.score:
                                maxScorePointerLast = Scores[possibleTag][wordAndTagIndex]
                        prevWord = word
                else:
                    print(f"Skipping wordAndTag {wordAndTag} due to curation issue.")
                    pass
        
            #Sequence Indentification
            #with open(os.path.join(os.getcwd, sys.argv[2] + ".out"), 'w') as outFile:
        #for line in lines:
            #wordAndTags = line.split(" ")
            wordAndTags.reverse()
            outputLine = ""
        
            #print(wordAndTags.reverse(), "Reversed wordAndTags for backtracking")
            for wordAndTagIndex,wordAndTag in enumerate(wordAndTags[1:]):
                #print(wordAndTagIndex, wordAndTag, "Backtracking index and wordAndTag")
                #word, tag = getWordAndTag(wordAndTag)
                #word = ("/".join(wordAndTag.split("/")[:-1])).lower()
                #tag = (wordAndTag.split("/")[-1]).lower()

                word = "/".join(wordAndTag.split("/")[:-1])
                tag = wordAndTag.split("/")[-1]
                if word and tag:
                    #Backtrack using backpointers
                    predictedTag = maxScorePointerLast.tag
                    if predictedTag == 'UnknownTagForUnknownWord':
                        predictedTag = self.highest_value_key_tagUnigrams # assigning most common tag for unknown words.
                        unknownWordsTaggedToMostCommonTag += 1
                        if predictedTag == tag:
                            unknownWordsTaggedToMostCommonTagPredictedCorrectly += 1
                        else:
                            pass
                    elif predictedTag != tag:
                        if word not in wrongTagPredictionsGivenWord:
                            wrongTagPredictionsGivenWord[word] = {}
                        wrongTagPredictionsGivenWord[word][tag] = wrongTagPredictionsGivenWord[word].get(tag, 0) + 1
                    if maxScorePointerLast:
                        maxScorePointerLast = maxScorePointerLast.backpointer
                    #pass
                else:
                    print(f"Skipping wordAndTag {wordAndTag} due to curation issue.")
                    #predictedTag = "NN" # hightest tag, given when curation issue. Just to avoid breaking the flow.
                    predictedTag = self.highest_value_key_tagUnigrams
                    #pass
                if predictedTag == tag:
                    correctPredictions += 1
                totalPredictions += 1
                outputLine =  "/".join((wordAndTag.split("/")[:-1])) + "/" + predictedTag.upper() + " " + outputLine
            outputFile = outputFile + outputLine + "\n"
        self.fileWriter(outputFile, 'Viterbi')
        print(f"Accuracy over the test set is {(correctPredictions/totalPredictions)*100} %")
        print(f"Total correct predictions: {correctPredictions} out of {totalPredictions} predictions.")
        print(f"Total unknown words (words not found in training but found in testing) tagged to most common tag /NN (/nn): {unknownWordsTaggedToMostCommonTag}")
        print(f"Out of these, number of correct predictions: {unknownWordsTaggedToMostCommonTagPredictedCorrectly}")
        print("Some of the wrong tag predictions given a word are as follows: ")
        print("\n\n\n")
        
        print("Some of the wrong tag (Even tho the word was present in both train and test dataset) predictions given a word are as follows: ")
        for word in list(wrongTagPredictionsGivenWord.keys())[:10]:
            print(f"\tWord: {word} --> Wrongly predicted tags and their counts: {wrongTagPredictionsGivenWord[word]}")
if __name__ == "__main__":
    if len(sys.argv) == 3:
        with open(os.path.join(os.getcwd(), sys.argv[1]), 'r') as trainFile, open(os.path.join(os.getcwd(), sys.argv[2]), 'r') as testFile:
            trainLines = trainFile.readlines()
            #posTagger = Viterbi({}, {}, {}, set())
            #posTagger.training(trainLines)
            testLines = testFile.readlines()
            #posTagger.testAndValidate(testLines)
            
            print("-------------------Running Baseline Algorithm-------------------\n")

            #baselineObject = baseline.Baseline(posTagger.wordGivenTagBigrams, posTagger.tagUnigrams, posTagger.tagBigrams, posTagger.wordUnigrams)
            #baselineObject.training(trainLines)
            #baselineObject.testAndValidate(testLines)
            baselineObject = baseline.Baseline({}, {}, {}, set())
            baselineObject.training(trainLines)
            baselineObject.testAndValidate(testLines)

            print("-------------------Running Viterbi Algorithm-------------------\n")

            ViterbiObject = Viterbi({}, {}, {}, set())
            ViterbiObject.training(trainLines)
            ViterbiObject.testAndValidate(testLines)
            

    else:
        print("Please provide train and test files names in command line arguments and keep them in same folder as this program. ")