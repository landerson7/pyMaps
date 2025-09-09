import random

# Lists
def fiveChange(list):
    print("First: " + list[0] + ", Last: " + list[-1])
    list.append("London")
    removed = list.pop(random.randint(0,5)) # Note: to remove an item from a list we pop it
    print("Removed: " + removed)
    return list

def wordLengthSort(list):
    cities = sorted(list, key = len) # key can be a function
    return "Shortest: " + cities[0] + " Longest: " + cities[-1]

def threeCharPassFilter(listInp):
    newList = list()
    for word in listInp:
        if len(word) < 3:
            continue
        else:
            newList.append(word)
    return newList