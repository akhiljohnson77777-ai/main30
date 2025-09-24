import random
import time

def getRandomDate(startDate, endDate ):
    print("Printing Random Date between", startDate, "and", endDate)
    randomGenerator = random.random()
    dateFormat = '%m/%d/%y'

    startTime = time.mktime(time.strptime(startDate, dateFormat))
    endTime   = time.mktime(time.strptime(endTime, dateFormat))

    randomTime = startTime + randomGenerator * (endTime - startTime)
    randomDate = time.mktime(time.strptime(dateFormat, time.localtime(randomTime)))
    return randomDate

print("Random Date = ", getRandomDate())