'''
Welcome interface
'''
import  string, time
print("Welcome to TypeMaster!\nYou will need your username to create or access your account.")
username = input("Enter your username (case-sensitive): ")
end = 1
while end == 1:
  '''
  main dashboard
  '''
  print("\nYou can choose a difficulty level or go through a quick tutorial!\nEasy [1]/Medium [2]/Hard [3]/Tutorial [4]")
  lvlchoice = int(input("Enter your choice: "))
  lvlchoice.strip()
  if lvlchoice in "123":
    lvlchoice = int(lvlchoice)
    sampleText = chooseWordSet(lvlchoice)
    print(sampleText)
    print("Hit ENTER when finished")
    start = time.perf_counter()
    userText = input("Begin typing here: ")
    end = time.perf_counter()
    userTime = round(end-start)/60
    if len(userText)< (0.5*len(sampleText)):
      print("Invalid input, too little text")
    else:
      mistakes = findCharsMissed(sampleText, userText)
      wpm = calcWPM(sampleText, end, start)
      accuracy = calcAccuracy(sampleText, userText)
      print("\nWPM: "+str(wpm))
      print("Accuracy: "+str(accuracy))
      if accuracy <100:
        print(f"Mistake(s) you made: {mistakes}")
      freqmissed = FreqMissedChar(sampleText, userText)
      print("Frequently Missed Character:", freqmissed)
    print("\nWhat would you like to do next?\nNew Word Set [1]/Practice Frequently Missed Character [2]/Quit [3]")
    newchoice = input("Enter your choice: ")
    newchoice.strip()
    if newchoice == "1":
      continue
    elif newchoice == "2":
      #freq missed char
      sampleText = generateTargetedPractice(sampleText, userText)
      print(sampleText)
      if sampleText == "Great job! No mistakes found!":
        print("\nWhat would you like to do next?\nNew Word Set [1]/Quit [2]")
        newchoice = input("Enter your choice: ")
        newchoice.strip()
        if newchoice == "1":
          continue
        elif newchoice == "2":
          end = 0
        else:
          print("Invalid input.")
          endchoice = input("Press [1] to continue and [0] to quit: ")
          if endchoice == "1":
            continue
          else:
            end = 0
      else:
        print("Hit ENTER when finished")
        userText = input("Begin typing here: ")
        accuracy = calcAccuracy(sampleText, userText)
        print("Accuracy:", accuracy)
        #new choice
        print("\nWhat would you like to do next?\nNew Word Set [1]/Quit [2]")
        newchoice = input("Enter your choice: ")
        newchoice.strip()
        if newchoice == "1":
          continue
        elif newchoice == "2":
          end = 0
        else:
          print("Invalid input.")
          endchoice = input("Press [1] to continue and [0] to quit: ")
          if endchoice == "1":
            continue
          else:
            end = 0
    elif newchoice == "3":
      end = 0
    else:
      print("Invalid input.")
      endchoice = input("Press [1] to continue and [0] to quit: ")
      if endchoice == "1":
        continue
      else:
        end = 0
  elif lvlchoice == "4":
    print("\nHere is a quick tutorial!")
    print("        HOME ROW FINGER PLACEMENT GUIDE")
    print("Left Hand:   Pinky [A] | Ring [S] | Middle [D] | Index [F]")
    print("Right Hand:  Index [J] | Middle [K] | Ring [L] | Pinky [;]")
    print("Thumbs:      Rest lightly on the [SPACEBAR]")
    print("\nTip: Feel for the small bumps on the F and J keys!")
    input("\nPress Enter when your fingers are in position...")
    continue
  else:
    print("Invalid input.")
    endchoice = input("Press [1] to continue and [0] to quit: ")
    if endchoice == "1":
      continue
    else:
      end = 0

