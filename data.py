import random
"""def verifyUserAccount(usernname)"""

def chooseWordSet(choice):
    '''Contains words sets for user, return '''
    wordSets = {"Easy":["The cat sat on the mat. It was a warm and sunny day. The cat took a long nap.", "I like to read books at home. My favorite book is about a dog. I read it every night.",
    "We went to the park after school. The kids played on the swings. Then we had a snack.", "The sun is bright in the sky. Birds sing in the tall trees. It is a nice day to go outside.",
    "My mom made a cake for dinner. It was soft and sweet. We all had a big slice."]
    ,'Medium':["Every morning, my brother walks our dog around the neighborhood. They usually stop at the bakery near the corner. The owner always gives the dog a small treat.",
    "Our class planted a garden behind the school this spring. We grew tomatoes, carrots, and bright yellow flowers. Everyone took turns watering the plants after lunch.",
    "The library was quiet when we arrived on Saturday afternoon. I found a mystery novel on the shelf near the window. By the time we left, I had finished three chapters.",
    "Last summer, our family drove to the beach for a long weekend. We built sandcastles and searched for colorful shells. At night, we watched the waves under the bright moon.",
    "My grandmother taught me how to bake fresh bread from scratch. First, we mixed the flour, water, and yeast together. The kitchen smelled wonderful while the bread was baking.",]
    ,'Hard':["Have you ever seen a shooting star? Last night, my sister and I (wrapped in warm blankets) waited outside for hours. Suddenly, she pointed at the sky and shouted, wow, there it is!",
    "Our team's final game was intense; the score was tied until the last minute! Coach yelled from the sideline (as usual) and told us to stay focused. Can you guess who scored the winning goal?",
    "Why does my phone always die at the worst possible moment? I'd charged it all night (or so I thought) before the trip. Luckily, my friend brought a spare charger - what a lifesaver!",
    "The museum's newest exhibit features ancient tools, jewelry, and pottery. Our guide (a cheerful woman named Rosa) answered every question we asked! Isn't it amazing how much history survives?",
    "Don't forget to bring your notebook, pencils, and calculator tomorrow! The test covers chapters four through seven (including the review section). Are you ready, or do you need extra time to study?"]}
    sent = ''
    number = random.randrange(5)
    if choice == 1:
        sent = wordSets["Easy"][number]
    elif choice == 2:
        sent = wordSets["Medium"][number]
    elif choice == 3:
        sent = wordSets["Hard"][number]
    return sent



def saveUserStats(username, dataFile):
    '''Saves into a file'''
    '''Data format for each line:username password accuracy WPM mostFreqMiss '''
    inFile = open(dataFile)
    #outFile = open('dataFilePlaceholder', 'w')
    infoDict = {}
    #reading the data file into dictionary
    for line in inFile:
        lst = line.split()
        infoDict[lst[0]] = [lst1[1], lst[2], lst[3], lst[4]]
    items = infoDict.items()
    inFile.close()
    #outFile.close()
    return items


#def displayUserStats(dataFile):
    '''Prints user data to screen'''
    inFile = open(dataFile)
    for line in inFile.split():
        print(File)
        
#print("chooseWordSet testerEas", chooseWordSet(3))
print("saveUserStats tester", saveUserStats("player1", "TypeMaster Data.txt" ))
