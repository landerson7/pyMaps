
# This function will be used to select if we want to capitalize the string at all
# If operation = 0, string in all caps
# If operation = 1, string in all lowercase
# If operation = 2, only the first letter should be capitalized 
def stringCaps (s: str, operation: int):
    if operation == 0:
        return s.capitalize()
    elif operation == 1:
        return s.lower()
    elif operation == 2:
        return s[0].capitalize() + s[1:].lower()
    else:
        return "error"

# Searches a sentence for a specific word
def stringSearch (sentence, search: str):
    count = 0
    for word in sentence.split():
        if word != search:
            continue
        elif word == search:
            count+=1
    return count

def palindromeCheck(word):
    if word == word[::-1]:
        return True
    else: 
        return False

def domainExtraction(email):
    domain = email.split("@")
    return domain[-1]

def firstLastThree(input):
    return input[0:3:1] + input[len(input)-3:len(input):1]

def secondWordReverse(sentence):
    counter = 0
    newSent = ""
    for word in sentence.split():
        if counter % 2 != 0:
            newSent = newSent + " " + word[::-1]
        else:
            newSent = newSent + " " + word
        counter = counter + 1
    return newSent

def longestWord(sentence):
    return max(sentence.split(), key = len)


def vowelReplacement(sentence):
    result = ""
    for ch in sentence:
        if ch.lower() in "aeiou":  # .lower() to also catch uppercase vowels
            result += "*"
        else:
            result += ch
    return result
