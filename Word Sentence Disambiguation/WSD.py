import os, sys, math, copy

class CrossValidation:
    def __init__(self, model, dataset, k_folds = 5, generateAnswersForTestSetToFile = False, printDebugOp = False):
        self.dataset = dataset
        self.k_folds = k_folds
        self.model = model
        self.generateAnswersForTestSetToFile = generateAnswersForTestSetToFile
        self.answers = []
        self.printDebugOp = printDebugOp

        #self.datasetLength = len(next(iter(dataset)))
        #print(f"Dataset keys: {list(self.dataset.keys())}")
        #print(f"Dataset first key length: {len(self.dataset[next(iter(self.dataset))])}")
        self.datasetLength = len(self.dataset[next(iter(self.dataset))])
        print(f"Dataset length: {self.datasetLength}")
        self.foldSize = math.ceil(self.datasetLength / k_folds)
        #print(f"Fold Size is {self.foldSize}")
        foldAccuracies = []
        foldRecalls = []

        for fold in range(self.k_folds):
            testFoldStartIndex = fold * self.foldSize
            testFoldEndIndex = min(testFoldStartIndex + self.foldSize, self.datasetLength)
            #print("Test fold will be", testFoldStartIndex , "to", testFoldEndIndex)

            trainSetFold = {}
            testSetFold = {}
            for key in self.dataset.keys():
                #print(f"For fold {fold}, indexes used for trainset are 0 to {testFoldStartIndex} and {testFoldEndIndex} to {self.datasetLength}")
                #print(f"For fold {fold}, indexes used for testset are {testFoldStartIndex} to {testFoldEndIndex}")
                trainSetFold[key] = self.dataset.get(key)[0:testFoldStartIndex] + self.dataset.get(key)[testFoldEndIndex:self.datasetLength]
                testSetFold[key] = self.dataset.get(key)[testFoldStartIndex: testFoldEndIndex]
            
            foldModel = copy.deepcopy(self.model)

            #print(f"For fold {fold}--------------------------------")
            
            foldModel.fit(trainSetFold, testSetFold)
            foldModel.predict()
            accuracyForFold = foldModel.metrics["accuracy"]
            recallForFold = foldModel.metrics["recall"]
            if self.printDebugOp:
                print(f"For fold {fold}")
                print(f"Accuracy of fold {fold} is {accuracyForFold}")
                print("\n++++++++++++++++++++++++++++++++++++++\n\n")
            foldAccuracies.append(accuracyForFold)
            foldRecalls.append(recallForFold)
            if self.generateAnswersForTestSetToFile:
                self.answers.append(foldModel.answers)
            #for key in self.dataset.keys():
                #print(f"For fold {fold} train Dataset, for key {key}, length of dataset is {len(trainSetFold[key])}")
                #print(f"For fold {fold} test Dataset, for key {key}, length of dataset is {len(testSetFold[key])}")

            #print("Test fold will be", testFoldStartIndex , "to", testFoldEndIndex)
        self.foldAccuracies = foldAccuracies
        self.foldRecalls = foldRecalls
    
    def getAccuracies(self):
        return self.foldAccuracies   
    
    def getRecalls(self):
        return self.foldRecalls
    
    def getAnswers(self):
        if self.generateAnswersForTestSetToFile:
            return self.answers

class NaiveBaseWSD:

    #class wordGivenSenceCounts:
    #    def __init__(self):
    #        self.featureCounts = {}
    #        self.senceCount = 0
    
    def __init__(self, generateAnswersForTestSetToFile = False, printDebugOp = False, useAlpha = False):
        self.wordGivenSenceCounts = {}
        self.senceOccurancePerSentenceCounts = {}
        self.generateAnswersForTestSetToFile = generateAnswersForTestSetToFile
        self.printDebugOp = printDebugOp
        self.wrongPredictions = []
        self.metrics = {"accuracy" : "Unknown", "recall": {}, "precision": {}, "f-1": "Unknown"}
        self.useALpha = useAlpha
        #self.trainDataSet = trainDataSet
        #self.testDataSet = testDataSet

    def fit(self, train, test):
        # self.train = train
        self.test = test
        senceList = train["sence"]
        sentenceList = train["sentence"]
        self.summationOfAllSenceCounts = len(senceList)

        for i in range(len(senceList)):
            currentSence = senceList[i]
            currentSentenceInWords = sentenceList[i]
        
            self.senceOccurancePerSentenceCounts[currentSence] = self.senceOccurancePerSentenceCounts.get(currentSence, 0) + 1
        
            if self.wordGivenSenceCounts.get(currentSence) is None:
                self.wordGivenSenceCounts[currentSence] = {}
        
            for word in currentSentenceInWords:
                self.wordGivenSenceCounts[currentSence][word] = self.wordGivenSenceCounts[currentSence].get(word, 0) + 1

        self.numberOfUniqueSences = len(self.wordGivenSenceCounts.keys())
        
        if self.printDebugOp:
            print("++++++++++++++++++++++++++++++++++++++")
            print(f"Debugging o/p for fold")
            print("After trainining, for fold ")
            for sence in self.senceOccurancePerSentenceCounts.keys():
                print(f"sence {sence} occured {self.senceOccurancePerSentenceCounts[sence]} times")
                print(f"Vocabulary length (|V|) of sence {sence} is {len(self.wordGivenSenceCounts[sence].keys())}")

                max_key = max(self.wordGivenSenceCounts[sence], key=self.wordGivenSenceCounts[sence].get)
                print(f"For the sence {sence} word with highest frequencey is '{max_key}' with value {self.wordGivenSenceCounts[sence].get(max_key)}")
        #print("\n++++++++++++++++++++++++++++++++++++++\n\n")
        
        	

    def predict(self, test = None):
        senceList = self.test["sence"]
        sentenceList = self.test["sentence"]
        
        if self.generateAnswersForTestSetToFile:
            self.answers = []
            #print("Generated answers array")
        #wordGivenSenceCountsTrain = {}
        #for sence in self.wordGivenSenceCounts.keys()
        #	wordGivenSenceCountsTrain[sence] = len(self.wordGivenSenceCounts.get(sence))
        
        self.totalPredictions = len(senceList)
        self.correctPredictions = 0
        

        # Filling up recall dictionary for 
        self.senceOccurancePerSentenceCountsTest ={}
        for sence in self.wordGivenSenceCounts.keys():
            self.metrics["recall"][sence] = 0
            self.senceOccurancePerSentenceCountsTest[sence] = 0
            #print(self.senceOccurancePerSentenceCountsTest[sence])
        
        # filling up sence occurance counts for test dataset
        #self.senceOccurancePerSentenceCountsTest ={}
        for datasetIndex in range(len(senceList)):
            #print(f"n {senceList[datasetIndex]}")
            self.senceOccurancePerSentenceCountsTest[senceList[datasetIndex]] += 1 

        for i in range(len(sentenceList)):
            currentSenence = sentenceList[i]
            maxPredictionKey = {"Sence" : -math.inf}
            for sence in self.wordGivenSenceCounts.keys():
                probabilityFeatureGivenSence = 0
                for word in currentSenence:
                    #print(f"Alpha is {self.useALpha}")
                    if self.useALpha:
                        probabilityFeatureGivenSence +=  math.log( 
                            (self.wordGivenSenceCounts.get(sence).get(word, 0) + 0.000000000000000000000000000000000000000001*1 ) / 
                            ( self.senceOccurancePerSentenceCounts.get(sence) + 0.000000000000000000000000000000000000000001*len(self.wordGivenSenceCounts.get(sence)) )
                            ,   2 
                            )
                    else:
                        probabilityFeatureGivenSence +=  math.log( 
                            (self.wordGivenSenceCounts.get(sence).get(word, 0) + 1 ) / 
                            ( self.senceOccurancePerSentenceCounts.get(sence) + len(self.wordGivenSenceCounts.get(sence)) )
                            , 2 
                            )
                #print(len(self.wordGivenSenceCounts.get(sence).keys()))
                #probabilityFeatureGivenSence += math.log( ( (self.senceOccurancePerSentenceCounts.get(sence) + 1 ) / (self.summationOfAllSenceCounts + self.numberOfUniqueSences) ), 2)
                probabilityFeatureGivenSence += math.log( ( self.senceOccurancePerSentenceCounts.get(sence)  / self.summationOfAllSenceCounts ), 2)
				
                if maxPredictionKey.get(next(iter(maxPredictionKey))) < probabilityFeatureGivenSence:
                    maxPredictionKey = {sence: probabilityFeatureGivenSence}
            prediction = next(iter(maxPredictionKey))
            if prediction == senceList[i]:
                self.correctPredictions += 1
                self.metrics["recall"][senceList[i]] += 1
            else:
                #self.wrongPredictions.append()
                pass
            if self.generateAnswersForTestSetToFile:
                self.answers.append([self.test["instanceId"][i], next(iter(maxPredictionKey))])
                #print([self.test["instanceId"][i], next(iter(maxPredictionKey))])
        #return self.correctPredictions/ self.totalPredictions
        self.metrics["accuracy"] = self.correctPredictions/ self.totalPredictions

        if self.printDebugOp:
            print(f"\n analyzing the recall:")
            print(f"Length of train dataset was {self.totalPredictions}")
            print(f"Correct predictions are {self.correctPredictions}")
        for sence in self.metrics["recall"]:
            
            if self.printDebugOp:
                print(f"TP for sence: {sence} are {self.metrics['recall'][sence]}")
                print(f"True Positive + false negative cases for sence: {sence} are {self.senceOccurancePerSentenceCountsTest.get(sence)}")
            if self.senceOccurancePerSentenceCountsTest.get(sence):
                self.metrics["recall"][sence] /= self.senceOccurancePerSentenceCountsTest.get(sence)
                if self.printDebugOp:
                    print(f"Recall for sence: {sence} is: {self.metrics['recall'][sence]}")
            else:
                self.metrics["recall"][sence] = "Unknown, denominator zero"
                if self.printDebugOp:
                    print(f"Can't calculate recall, denominator is zero!")
            if self.printDebugOp:
                print(f"Recall for sence: {sence} is: {self.metrics['recall'][sence]}")    
            
    #def printTestRetultsToARGVFile(self, filename = sys.argv[2]):
        


def curateWord(word):
    word = word.strip().lower()
    wordStartIndex = 0
    wordEndIndex = len(word) - 1

    for char in word:
        if not ( (ord(char) >= 65 and ord(char) <= 90) or (ord(char) >= 97 and ord(char) <= 122) or (ord(char) >= 48 and ord(char) <= 57) ):
            wordStartIndex += 1
        else:
            break

    for char in reversed(word):
        if not ( (ord(char) >= 65 and ord(char) <= 90) or (ord(char) >= 97 and ord(char) <= 122) or (ord(char) >= 48 and ord(char) <= 57) ):
            wordEndIndex -= 1
        else:
            break
    
    if wordStartIndex < wordEndIndex:
        #print("if condition met")
        return word[wordStartIndex: wordEndIndex + 1]
    else:
        #print("else condition met", wordStartIndex, wordEndIndex)
        return ""


def parseDataSetForAssignment3(trainTestFile, filterStopWords = False, printDebugOp = False):
    #count = 0
    sence = []
    sentence = []
    instanceId = []
    senceId = []

    if printDebugOp:
        senceOccurance = {}
    stopWords = set()
    if filterStopWords:
        print("Filtering out stop words")
        stopWords = {"a", "an", "the", "i", 'is', 'was', 'were', 'this', 'that', 'there', 'here', 'of', 'and', 'to', 'in', 'for', 'as', 'on', 'at', 'from', 'by', 'be', 'with', 'it', 'we', 'which', 'but', 'are', 'have', 'had', 'have', 'has', 'its', 'it\'s', 'their', 'they', 'he', 'his', 'she', 'her', 'it', 'or'}

    PredictSenceForWord = sys.argv[1].split(".")[0].strip()
    removeHeadTag = " <head>" + PredictSenceForWord + "</head> "
    print("Removing head tag:", removeHeadTag)

    while True:
        #print(trainTestFile.readline())
        #count += 1
        #if count == 10:
        #    break

        instanceLine = trainTestFile.readline().strip() # skip <instance> line & empty lines between tuples.
        while (instanceLine == "" or instanceLine == "\n") and instanceLine is not None:
            instanceLine = next(trainTestFile, None)
            #print("Skipping blank line", instanceLine)
        #else:
        #    print("Not a blank line", instanceLine)
        #if not instanceLine:
        #    break
        if instanceLine is None:
            break

        senceLine = trainTestFile.readline().strip() # Keep this for printing results and file generation.


        trainTestFile.readline() # skip <context>
        currentSentence = trainTestFile.readline().strip()
        trainTestFile.readline() # skip </context>
        trainTestFile.readline() # skip </instance>
        #trainTestFile.readline() # skip blank line

        currentSence = senceLine.split('"')[3]
        #print(f"Sence: {currentSence}, Sentence: {currentSentence}")
        sence.append(currentSence)
        if printDebugOp:
            if currentSence not in senceOccurance:
                senceOccurance[currentSence] = 0
            else:
                senceOccurance[currentSence] += 1
        
        #print(PredictSenceForWord)

        currentSentence = currentSentence.replace(removeHeadTag, '')
        currentSentenceInWords = currentSentence.split(" ")
        sentenceWordsCurated = []
        for i in range(len(currentSentenceInWords)):
            curatedWord = curateWord(currentSentenceInWords[i])
            if curatedWord != "" and curatedWord is not None and curatedWord not in stopWords:
                sentenceWordsCurated.append(curatedWord)
        #print(sentenceWordsCurated)
        sentence.append(sentenceWordsCurated)
    
        currentInstanceId = instanceLine.split('"')[1]
        currentSenceId = instanceLine.split('"')[3]
        instanceId.append(currentInstanceId)
        senceId.append(currentSenceId)

    parsedDataset = {"sence" : sence, "sentence" : sentence, "instanceId" : instanceId, "senceId" : senceId}

    #print(parsedDataset)

    #print(len(parsedDataset["sence"]))
    #print(len(parsedDataset["sentence"]))
    if printDebugOp:
        print(f"The entier Dataset length was {len(sence)} and counts each sence occured are: {senceOccurance}")
    return parsedDataset

def printWrongAnswers(parsedDataset, answers, limit = 3):
    #print(len(answers))
    answers = answers[0] + answers[1] + answers[2] + answers[3] + answers[4]
    print(f"printing {limit} wrong answers")
    for answer in range(len(answers)):
        if answers[answer][1] != parsedDataset["sence"][answer]:
            limit -= 1
            print(f"Wrong prediction for instance {parsedDataset['instanceId'][answer]}, predicted: {answers[answer][1]}, should be: {parsedDataset['sence'][answer]}")
            if limit == 0:
                return

def printAnswersForFolds(answers):
    with open(os.path.join(os.getcwd(), sys.argv[1] + ".out"), 'w') as outputFile:
        for fold in range(len(answers)):
            outputFile.write("Fold " +str(fold + 1) + "\n")
            for answer in answers[fold]:
                outputFile.write(answer[0] + " " + answer[1] + "\n")

if __name__ == "__main__":
    with open(os.path.join(os.getcwd(), sys.argv[1]), "r") as trainTestFile:
        print(sys.argv)
        if len(sys.argv) >=3 and sys.argv[2].lower() == "true":
            filterOutStopWords = True
        else:
            filterOutStopWords = False
        
        if len(sys.argv) >=4 and sys.argv[3].lower() == "true":
            printDebugOp = True
        else:
            printDebugOp = False

        if len(sys.argv) >= 5 and sys.argv[4].lower() == "true":
            useAlpha = True
        else:
            useAlpha = False

        parsedDataset = parseDataSetForAssignment3(trainTestFile, filterOutStopWords, printDebugOp)
        modelNB = NaiveBaseWSD(generateAnswersForTestSetToFile = True, printDebugOp = printDebugOp, useAlpha = useAlpha)
        CrossValidationModel = CrossValidation(modelNB, parsedDataset, 5, generateAnswersForTestSetToFile = True, printDebugOp = printDebugOp)
        accuracies = CrossValidationModel.getAccuracies()
        accuracies = [accuracy*100 for accuracy in accuracies]
        print("Recalls for each fold are", CrossValidationModel.getRecalls())
        print("Accuracies for each fold are:", accuracies)
        print("Average accuracy is:", sum(accuracies)/len(accuracies))
        printAnswersForFolds(CrossValidationModel.getAnswers())

        printWrongAnswers(parsedDataset, CrossValidationModel.getAnswers(), 3)
        #print(parsedDataset)
        #print(curateWord("...hello!!!"))
