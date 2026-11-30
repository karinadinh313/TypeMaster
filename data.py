import random
"""def verifyUserAccount(usernname)"""

def chooseWordSet(choice):
    '''Contains words sets for user, return '''
    wordSets = {"Easy":["the cat sat on the mat it was a warm and sunny day the cat took a long nap", "i like to read books at home my favorite book is about a dog.",
    "we went to the park after school the kids played on the swings.", "the sun is bright in the sky and birds sing in the tall trees.", "my mom made a cake for dinner it was soft and sweet."],
                
    'Medium':["Every morning my brother walks our dog around the neighborhood. They usually stop at the bakery near the corner.",
    "Our class planted a garden behind the school this spring. We grew tomatoes, carrots, and bright yellow flowers.",
    "The library was quiet when we arrived on Saturday afternoon. I found a mystery novel on the shelf near the window.",
    "Last summer, our family drove to the beach for a long weekend. We built sandcastles and searched for colorful shells.",
    "My grandmother taught me how to bake fresh bread from scratch. First, we mixed the flour, water, and yeast together. "],
    
    'Hard':["Have you ever seen a shooting star? Last night, my sister and I (wrapped in warm blankets) waited outside for hours. Suddenly, she pointed at the sky and shouted, wow, there it is!",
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
   


        

