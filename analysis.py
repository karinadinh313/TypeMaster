def findCharsMissed(sampleText, userText):
    mistakes = []
    i = 0
    j = 0

    while i < len(sampleText) and j < len(userText):

        # Correct character
        if sampleText[i] == userText[j]:
            i += 1
            j += 1

        # Extra character
        elif (j + 1) < len(userText) and sampleText[i] == userText[j + 1]:
            j += 1

        # Missing character
        elif (i + 1) < len(sampleText) and sampleText[i + 1] == userText[j]:
            mistakes.append(sampleText[i])
            i += 1

        # Incorrect character
        else:
            mistakes.append(sampleText[i])
            i += 1
            j += 1

    # Missing characters at the end
    while i < len(sampleText):
        mistakes.append(sampleText[i])
        i += 1

    # Extra characters at the end
    while j < len(userText):
        j += 1

    return mistakes


def calCharacterMissed(sampleText, userText):
    mistakes = findCharsMissed(sampleText, userText)
    return len(mistakes)


def calcAccuracy(sampleText, userText):
    totalChars = len(sampleText)
    missedChars = calCharacterMissed(sampleText, userText)

    if totalChars == 0:
        return 0

    accuracy = (totalChars - missedChars) / totalChars * 100
    return accuracy


def FreqMissedChar(sampleText, userText):
    mistakes = findCharsMissed(sampleText, userText)

    if len(mistakes) == 0:
        return None

    max_freq = 0

    for i in range(len(mistakes)):
        frequency = mistakes.count(mistakes[i])

        if frequency > max_freq:
            max_freq = frequency
            char = mistakes[i]

    return char

def generateTargetedPractice(sampleText, userText):
    result = FreqMissedChar(sampleText, userText)

    if result == None:
        return "Great job! No mistakes found!"
    char = result

    practiceSentences = {
    "a": "A cat ate a banana.",
    "b": "Bob bought a blue bag.",
    "c": "Cute cats catch cold mice.",
    "d": "Dad drives down the road.",
    "e": "Eve eats three green peas.",
    "f": "Five funny frogs find food.",
    "g": "Green grapes grow in gardens.",
    "h": "Harry has a happy home.",
    "i": "Iris is sitting inside.",
    "j": "Jack and Jill jump joyfully.",
    "k": "Kate keeps keys in kitchens.",
    "l": "Lily loves little yellow lilies.",
    "m": "Mom makes many mini muffins.",
    "n": "Nine noisy neighbors need naps.",
    "o": "Tom cooks hot corn soup.",
    "p": "Peter picks purple peppers.",
    "q": "The quiet queen asks questions.",
    "r": "Rabbits run around red roses.",
    "s": "Six small snakes slide slowly.",
    "t": "Tom takes two tiny turtles.",
    "u": "Lucy uses a blue umbrella.",
    "v": "Vivian visits five villages.",
    "w": "Wendy walks with William.",
    "x": "Max fixes six boxes.",
    "y": "Young Lily plays every day.",
    "z": "Zoe sees zebras at zoos."
    }

    char = char.lower()

    if char in practiceSentences:
        return practiceSentences[char]
    else: 
        return f"We currently don't have practice for character {char}."

def calcWPM(userText, end, start):
    userTime = round(end-start)/60
    if userTime <= 0:
        return 0

    wordCount = len(userText.split())

    wpm = wordCount / userTime

    return round(wpm, 2)
