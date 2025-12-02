#Q1
import sys, os
from sklearn.tree import DecisionTreeClassifier
from sklearn.tree import export_text


# choice = 
# 1 if run only 5 core features 
# 2 if run 3 new features
# 3 if run all new features (4) features
# 4 if run 5 core + 3 new features (new features: 6,7,8)
# 5 if run all 9 features

leftwordEOSCount = dict()
rightwordEOSCount = dict()

leftwordNEOSCount = dict()
rightWordNEOSCount = dict()


nominalEncoderLeft = dict()
nominalEncoderRight = dict()
testFileLineNumbers = []

def parseWord(completeWord):
    #print("Cleaning word:", completeWord)
    word = ""
    removedTheNonAlphaneumeric = False
    for index in range(len(completeWord)):
        #print("Index:", index)
        #print("Character:", completeWord[index])
        if (ord(completeWord[index]) >= 65 and ord(completeWord[index]) <= 90) or (ord(completeWord[index]) >= 97 and ord(completeWord[index]) <= 122) or (ord(completeWord[index]) >= 48 and ord(completeWord[index]) <= 57):
            word = word + completeWord[index]
    #print("Cleaned word:", word)
    return word

def parseFile(fileName):
    #print("Parsing file:", fileName)
    with open(fileName) as file:
        X = []
        y = []
        lines = file.readlines()
        totalLines = len(lines)
        #print("Total lines in file:", totalLines)

        for lineNumber, line in enumerate(lines):
            lineSplit = line.split()

            if lineSplit[2] == 'EOS' or lineSplit[2] == 'NEOS':
                x= []
                y.append(lineSplit[2])
                
                
                # Feature 1, preprocessing
                #Word to the left of “.” (L) (values: English vocab)
                # Just appending words for now, will nominally encode later because they are needed for features 6,7,8,9
                LeftlineCurser = lineNumber
                leftWords = lines[LeftlineCurser].split()[1].split('.') # letter/word before the dot
                leftWord = ""

                while LeftlineCurser >= 0:
                    leftWords = lines[LeftlineCurser].split()[1].split('.')
                    leftWords = leftWords[:-1]
                    leftWords.reverse()
                    for word in leftWords:
                        word = parseWord(word)
                        if word is not None and word != '':
                            leftWord = word
                            break
                    if leftWord is not None and leftWord != '':
                        break
                    else:
                        LeftlineCurser -= 1
                
                leftWord = parseWord(leftWord) # Just in case if above loops don't execute at all.
                
                #if fileName == "SBD.test" and lineNumber < 20:
                #    print("Left word after processing:", leftWord)
                
                if fileName == "SBD.train":
                    if leftWord not in nominalEncoderLeft:
                        nominalEncoderLeft[leftWord] = len(nominalEncoderLeft)
                    x.append(leftWord)
                else:
                    if leftWord in nominalEncoderLeft:
                        x.append(leftWord)
                    else:
                        x.append(leftWord)
                

                # Feature 2 pre-processing
                RightlineCurser = lineNumber
                RightWords = lines[RightlineCurser].split()[1].split('.') # letter/word before the dot
                RightWords = RightWords[-1:]
                rightWord = ""
                while RightlineCurser < totalLines:
                    for word in RightWords:
                        word = parseWord(word)
                        if word is not None and word != '':
                            rightWord = word
                            break
                    if rightWord is not None and rightWord != '':
                        break
                    else:
                        RightlineCurser += 1
                        if RightlineCurser < totalLines:
                            RightWords = lines[RightlineCurser].split()[1].split('.')

                rightWord = parseWord(rightWord) # Just in case if above loops don't execute at all.

                if fileName == "SBD.train":
                    if rightWord not in nominalEncoderRight:
                        nominalEncoderRight[rightWord] = len(nominalEncoderRight)
                    x.append(rightWord)
                else:
                    if rightWord in nominalEncoderRight:
                        x.append(rightWord)
                    else:
                        x.append(rightWord)
                

                # Feature 3
                #Length of L < 4 (values: binary)
                if len(leftWord) < 4:
                    x.append(1)
                else:
                    x.append(0)
                

                # Feature 4
                #Is L a number (values: binary)
                if leftWord.isnumeric():
                    x.append(1)
                else:
                    x.append(0)

                
                # Feature 5
                #Is R capitalized (values: binary)
                if len(rightWord) > 0 and ord(rightWord[0]) >=65 and ord(rightWord[0]) <= 90:
                    x.append(1)
                else:
                    x.append(0)

                # Pre-processing for Feature 6,7,8,9
                if lineSplit[2] == "EOS" and fileName == "SBD.train":
                    # New Feature - Feature 6 calculation
                    # How many times have we seen R word after an end of sentence
                    # Keeping this case sensitive as right words are capitalized at beginning of sentences
                    if rightWord in rightwordEOSCount:
                        rightwordEOSCount[rightWord] += 1
                    else:
                        rightwordEOSCount[rightWord] = 1
                    # New Feature - Feature 7 calculation
                    # How many times have we seen L word before an end of sentence
                    # Keeping this case sensitive too as left words that are abbrivations won't end the sentense.
                    if leftWord in leftwordEOSCount:
                        leftwordEOSCount[leftWord] += 1
                    else:
                        leftwordEOSCount[leftWord] = 1
                elif lineSplit[2] == "NEOS" and fileName == "SBD.train":
                    # New Feature - Feature 8 Calculation
                    # How many times we see R word after a non end of sentense
                    # Keeping this case sensitive for the same reason I have kept feature 6 case sensitive
                    if rightWord in rightWordNEOSCount:
                        rightWordNEOSCount[rightWord] += 1
                    else:
                        rightWordNEOSCount[rightWord] = 1
                    # New optional feature - Feature 9 calculation
                    # How many times we see L word before a non end of sentense
                    # Keeping this case sensitive for the same reason I have kept feature 7 case sensitive
                    if leftWord in leftwordNEOSCount:
                        leftwordNEOSCount[leftWord] += 1
                    else:
                        leftwordNEOSCount[leftWord] = 1      
                
                
                if fileName == "SBD.test":
                    testFileLineNumbers.append([lineSplit[0], lineSplit[1]])
                X.append(x)
        #So, now x[0], x[1] have left and right words and x[5], x[6] are their frequencies at the EOS respecitvely.
        # Also x[7], x[8] are their frequencies at the NEOS respectively.

        # below part fills x[5], x[6], x[7] and x[8] for both training and testing datasets
        # And then it nominally encodes left and the right words for both training and testing datasets
        for i in range(len(X)):
            #if i < 200 and fileName == "SBD.test":
            #    print(X[i], y[i])
            # Feature 6
            X[i].append(rightwordEOSCount.get(X[i][1], 0))
            # Feature 7
            X[i].append(leftwordEOSCount.get(X[i][0], 0))
            # Feature 8
            X[i].append(rightWordNEOSCount.get(X[i][1], 0))
            # Feature 9
            X[i].append(leftwordNEOSCount.get(X[i][0], 0))

            # Nomannly encoding left and right words
            # The train will always have some encoding but, test will have values that are not in the
            # train encoding set, so assigning them 0
            X[i][0] = nominalEncoderLeft.get(X[i][0], 0)
            X[i][1] = nominalEncoderRight.get(X[i][1], 0)
            #if i < 200 and fileName == "SBD.test":
            #    print(X[i], y[i])
        return X, y


def main():
    X_train, y_train = parseFile(sys.argv[1])
    X_test, y_test = parseFile(sys.argv[2])
    feature_names = [
        "Left Word",
        "Right Word",
        "Length of L < 4",
        "Is L a number",
        "Is R capitalized",
        "Frequency of R at EOS",
        "Frequency of L at EOS",
        "Frequency of R at NEOS",
        "Frequency of L at NEOS"
    ]
    #print("Training data x:", X_train)
    #print("Training data y:", y_train)
    #print("Test data x:", X_test)
    #print("Test data y:", y_test)
    
    #return 
    
    
    for choice in range(1, 6):
        print("\n------------------------------------------------------------------------")
        if choice == 1:
            print("\n Running the decision tree for only 5 core features\n")
            X_train_choice = [x[0:5] for x in X_train]
            X_test_choice = [x[0:5] for x in X_test]
            feature_names_choice = feature_names[0:5]
        elif choice == 2:
            print("\n Running the decision tree for 3 new features\n")
            X_train_choice = [x[5:8] for x in X_train]
            X_test_choice = [x[5:8] for x in X_test]
            feature_names_choice = feature_names[5:8]
        elif choice == 3:
            print("\n Running the decision tree for all 4 new features\n")
            X_train_choice = [x[5:9] for x in X_train]
            X_test_choice = [x[5:9] for x in X_test]
            feature_names_choice = feature_names[5:9]
        elif choice ==4:
            print("\n Running the decision tree for 5 core + 3 new features\n")
            X_train_choice = [x[0:8] for x in X_train]
            X_test_choice = [x[0:8] for x in X_test]
            feature_names_choice = feature_names[0:8]
        elif choice == 5:
            print("\n Running the decision tree for all 9 features\n")
            X_train_choice = X_train
            X_test_choice = X_test
            feature_names_choice = feature_names

        classifier = DecisionTreeClassifier()
        classifier.fit(X_train_choice, y_train)
        y_predictions = classifier.predict(X_test_choice)
        #print("Predictions:", y_predictions)
        # accuracy calculation
        correct = 0
        for i in range (len(y_test)):
            if y_test[i] == y_predictions[i]:
                correct += 1
        accuracy = (correct / len(y_test)) * 100

        #https://scikit-learn.org/stable/modules/generated/sklearn.tree.export_text.html
        tree_rules = export_text(classifier, feature_names=feature_names_choice)
        print("Decision Tree Structure is as follows:\n")
        print(tree_rules)
        print("Accuracy:", accuracy)
        with  open(os.path.join(os.getcwd(), "SBD.test.out.case" + str(choice)), 'w') as sbdTestOutFile:
            for i in range(len(y_predictions)):
                sbdTestOutFile.write(f"{testFileLineNumbers[i][0]} {testFileLineNumbers[i][1]} {y_predictions[i]}\n")
        print("\n------------------------------------------------------------------------")


if __name__ == "__main__":
    with open(os.path.join(os.getcwd(), "terminalOutputQ1.txt"), "w") as terminalOutput:
        sys.stdout = terminalOutput
        main()