#import modules
import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import os

# Create TTS engine
engine= pyttsx3.init()
engine.setProperty('rate',175) # words per minute - speech rate

def speak(text):
    print("Assistant:",text)
    engine.say(text)
    engine.runAndWait()

# take command function
def take_command():
    listener=sr.Recognizer() # Initializing speech recognizer
    with sr.Microphone() as source: # Using microphone as input source
        print("Listening....")
        audio=listener.listen(source)
        try:
            command=listener.recognize_google(audio)  # Converts audio to command text
            command= command.lower()
            print("You said:",command)
            return command
        except Exception as e:
            return ""

# Command taking function
def run_assistant():
    command=take_command()
    # if command contains date 
    if 'date' in command:
       date= datetime.datetime.now()
       speak(f"Today date is {date}")
    # if command is open notepad
    elif 'open notepad' in command:
        speak("Opening notepad")
        os.system('notepad') 
    # Open youtube in command 
    elif 'open youtube' in command:
        speak("Opening youtube")
        webbrowser.open("https://www.youtube.com/")
    elif 'ok siri' in command:
        query=command.replace("okay siri","")
        google_url=f"https://www.google.com/search?q={query}"
        speak(f"Opening your {query} i google")
        webbrowser.open(google_url)
    elif "stop" in command:
        speak("Okay bye bye...")
        exit()
    else:
        print("Give commands like open youtube, open notepad or ask any query")
        

# main
    if __name__=="__main__":
        speak("Hey, how are you, today i will assist you for your queries")
        while True:
            run_assistant()
