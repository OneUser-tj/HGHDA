from random import random, shuffle
from util.io import FileIO
class DataSplit(object):

    def __init__(self):
        pass
    @staticmethod
    def crossValidation(data,k,output=False,path='./',order=1):
        if k<=1 or k>10:
            k=3
        for i in range(k):
            trainingSet = []
            testSet = []
            for ind,line in enumerate(data):
                if ind%k == i:
                    testSet.append(line[:])
                else:
                    trainingSet.append(line[:])
            yield trainingSet,testSet

    @staticmethod
    def coldStartCrossValidation(data, k, output=False, path='./', order=1):
        """Cold-start CV: split by herb (user), not by record."""
        if k <= 1 or k > 10:
            k = 3
        # Extract all unique herbs
        herbs = list(set(line[0] for line in data))
        shuffle(herbs)
        fold_size = len(herbs) // k
        for i in range(k):
            if i < k - 1:
                test_herbs = set(herbs[i * fold_size : (i + 1) * fold_size])
            else:
                test_herbs = set(herbs[i * fold_size:])
            trainingSet = []
            testSet = []
            for line in data:
                if line[0] in test_herbs:
                    testSet.append(line[:])
                else:
                    trainingSet.append(line[:])
            yield trainingSet, testSet


