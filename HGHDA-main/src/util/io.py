import os.path
from os import makedirs,remove
from re import compile,findall,split
from .config import OptionConf
import random
class FileIO(object):
    def __init__(self):
        pass

    @staticmethod
    def writeFile(dir,file,content,op = 'w'):
        if not os.path.exists(dir):
            os.makedirs(dir)
        with open(dir+file,op) as f:
            f.writelines(content)

    @staticmethod
    def deleteFile(filePath):
        if os.path.exists(filePath):
            remove(filePath)

    @staticmethod
    def loadDataSet(conf, file, bTest=False):
        trainingData = []
        testData = []
        ratingConfig = OptionConf(conf['ratings.setup'])
        if not bTest:
            print('loading training data...')
        else:
            print('loading test data...')
        with open(file) as f:
            ratings = f.readlines()
        # ignore the headline
        if ratingConfig.contains('-header'):
            ratings = ratings[1:]
        # order of the columns
        order = ratingConfig['-columns'].strip().split()
        delim = ' |,|\t'
        if ratingConfig.contains('-delim'):
            delim=ratingConfig['-delim']
        for lineNo, line in enumerate(ratings):
            hda = split(delim,line.strip())
            if not bTest and len(order) < 2:
                print('The rating file is not in a correct format. Error: Line num %d' % lineNo)
                exit(-1)
            try:
                herbId = hda[int(order[0])]
                diseaseId = hda[int(order[1])]
                if len(order)<3:
                    rating = 1 #default value
                else:
                    rating  = hda[int(order[2])]
            except ValueError:
                print('Error! Have you added the option -header to the rating.setup?')
                exit(-1)
            if bTest:
                testData.append([herbId, diseaseId, float(rating)])
            else:
                trainingData.append([herbId, diseaseId, float(rating)])

        # Try to load negative samples, but continue if file is unavailable or empty
        try:
            with open('./dataset/negativehdlist.txt') as f:
                ratings = f.readlines()
            # ignore the headline
            if ratingConfig.contains('-header'):
                ratings = ratings[1:]
            # Filter out Git LFS pointer lines
            ratings = [r for r in ratings if not r.startswith('oid sha256') and not r.startswith('version') and not r.startswith('size')]
            
            if len(ratings) > 0:
                # order of the columns
                order = ratingConfig['-columns'].strip().split()
                delim = ' |,|\t'
                if ratingConfig.contains('-delim'):
                    delim=ratingConfig['-delim']
                # Use all available samples or requested sample size, whichever is smaller
                sample_size = min(len(ratings), 2354225)
                new_ratings = random.sample(ratings, sample_size) if sample_size <= len(ratings) else ratings

                for lineNo, line in enumerate(new_ratings):
                    try:
                        hda = split(delim,line.strip())
                        if len(hda) >= 2:
                            herbId = hda[int(order[0])]
                            diseaseId = hda[int(order[1])]
                            if len(order)<3:
                                rating = 0 #default value
                            else:
                                rating  = hda[int(order[2])] if len(hda) > int(order[2]) else 0
                            if bTest:
                                testData.append([herbId, diseaseId, float(rating)])
                            else:
                                trainingData.append([herbId, diseaseId, float(rating)])
                    except (ValueError, IndexError):
                        continue
        except FileNotFoundError:
            print("Warning: negativehdlist.txt not found, skipping negative samples")
        
        if bTest:
            return testData
        else:
            return trainingData

    @staticmethod
    def loadHerbList(filepath):
        herbList = []
        with open(filepath) as f:
            for line in f:
                herbList.append(line.strip().split()[0])
        return herbList




