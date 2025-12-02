import sys, os, math
import Viterbi

class Baseline(Viterbi.PosTagger):
    def __init__(self, wordGivenTagBigrams, tagUnigrams, tagBigrams, wordUnigrams):
        super().__init__(wordGivenTagBigrams, tagUnigrams, tagBigrams, wordUnigrams)
    
    def testAndValidate(self, lines):
        totalUniqueWords = len(self.wordUnigrams)
        print(len(self.tagUnigrams), "Total unique tags calculated in training phase.")
        print(totalUniqueWords, "Total unique words calculated in training phase.")
        
        totalPredictions = 0
        correctPredictions = 0
        unknownWordsTaggedToMostCommonTag = 0
        unknownWordsTaggedToMostCommonTagPredictedCorrectly = 0
        
        outputContent = ""
        wrongTagPredictionsGivenWord = {}

        for line in lines:
            wordAndTags = line.strip().split()
            outputLine = ""
            for wordAndTag in wordAndTags:
                #word = ("/".join(wordAndTag.split('/')[:-1]) ).lower()
                #tag = (wordAndTag.split('/')[-1]).lower()
                word = "/".join(wordAndTag.split("/")[:-1])
                tag = wordAndTag.split("/")[-1]
                if word and tag:
                    possibleTagsForTheWord = self.wordGivenTagBigrams.get(word, {'UnknownTagForUnknownWord': 0})
                    rawPredicted = max(possibleTagsForTheWord, key=possibleTagsForTheWord.get)
                    was_unknown = (rawPredicted == 'UnknownTagForUnknownWord')
                    if was_unknown:
                        predictedTag = self.highest_value_key_tagUnigrams
                        unknownWordsTaggedToMostCommonTag += 1
                    else:
                        predictedTag = rawPredicted

                    if predictedTag == tag:
                        correctPredictions += 1
                        if was_unknown:
                            unknownWordsTaggedToMostCommonTagPredictedCorrectly += 1
                    else:
                        if word not in wrongTagPredictionsGivenWord:
                            wrongTagPredictionsGivenWord[word] = {}
                        wrongTagPredictionsGivenWord[word][tag] = wrongTagPredictionsGivenWord[word].get(tag, 0) + 1

                    totalPredictions += 1
                    outputLine =  outputLine + "/".join((wordAndTag.split("/")[:-1])) + "/" + predictedTag.upper() + " "
                else:
                    print(f"Skipping wordAndTag {wordAndTag} due to curation issue.")
                    predictedTag = self.highest_value_key_tagUnigrams
                    if predictedTag == tag:
                        correctPredictions += 1
                    totalPredictions += 1
                    outputLine =  outputLine + "/".join((wordAndTag.split("/")[:-1])) + "/" + predictedTag.upper() + " "
            outputContent = outputContent + outputLine + "\n"
        self.fileWriter(outputContent, 'baseline')
        print(f"Accuracy over the test set is {(correctPredictions/totalPredictions)*100} %")
        print(f"Total correct predictions: {correctPredictions} out of {totalPredictions} predictions.")
        print(f"Total unknown words (words not found in training but found in testing) tagged to most common tag /NN (/nn): {unknownWordsTaggedToMostCommonTag}")
        print(f"Out of these, number of correct predictions: {unknownWordsTaggedToMostCommonTagPredictedCorrectly}")
        print("\n\n\n")
        print("Some of the wrong tag (Even tho the word was present in both train and test dataset) predictions given a word are as follows: ")
        for word in list(wrongTagPredictionsGivenWord.keys())[:10]:
            print(f"\tWord: {word} --> Wrongly predicted tags and their counts: {wrongTagPredictionsGivenWord[word]}")
