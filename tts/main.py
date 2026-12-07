import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('rate', 400)
engine.setProperty('voice', voices[1].id)
name = input("Enter your name: ")
engine.say(name)
engine.runAndWait()