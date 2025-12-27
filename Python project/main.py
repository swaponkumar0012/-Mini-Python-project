# Rule based AI python ChatBot 

import datetime
import time

name = input("Wellcome, Enter your name:")
presentHour = datetime.datetime.now().hour

if 5 <=presentHour <= 11:
    print("Good morning,", name)
elif  11 <=presentHour <= 17: 
    print("Good afternoon,", name)
elif  17 <=presentHour <= 20:
    print("Good evening,", name)

else:
    print("Good night,", name)



print("Namaste! Wellcome to your buddy chatbot" )
print("You can ask me basic questiopn,Type 'bye' to exit from the bot ")

# Chatbot memory creation [dictionary of responses]

resposes={
    "hello":"Hi, welcome. How can I help you?",
    "how are you":"I am fine. Thanks you.",
    "who are you":"I am smart AI chatbot",
    "motivate me":"Keep going.Every bug your project make you a bettar deveploper",
    "happy":"Great to hear that.",
    "function kya hota hei":"Jaker chapter 7 padho."
    }

#Method/Function to get response of Chatbot

def getResponseOfBot(userQuestiopn):
    userQuestiopn =userQuestiopn.lower()
    for eachKey in resposes :
        if eachKey in userQuestiopn :
            return resposes[eachKey]
        
    return "I am not able to  tell that yet. I am still i learning mode,"

    
# Take user input

while True: 

    userInput= input("please ask your questeion :")
    reply=getResponseOfBot(userInput)
    print("Bot Rsponse:",reply)

    if "bye" in userInput.lower():
        break