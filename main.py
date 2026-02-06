from time import strftime

import speech_recognition as sr
import os
import webbrowser
import site
import openai
import datetime
import subprocess
music_process = None
from wikipedia import languages

def say(text):
    os.system(f"say {text}")

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 0.6
        audio = r.listen(source)

        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-IN")
            print(f"User Said:{query}")
            return query
        except Exception as e:
            return "Some error occured. Sorry from Jarvis"

if __name__ == '__main__':
    print('Amjad Khan')
    say("Hello I am Jarvis A.I")
    while True:
       print("Listening...")
       query = take_command()
       #todo: Add more sites
       sites = [
           ["youtube", "https://www.youtube.com"],
           ["wikipedia", "https://www.wikipedia.org"],
           ["google", "https://www.google.com"]
       ]

       for site in sites:
         if f"open {site[0]}".lower() in query.lower():
           say(f"Opening {site[0]} Sir....")
           webbrowser.open(site[1])

        # todo: Add a feature to play a specific song
         if "open music" in query.lower() or "play music" in query.lower():
             if music_process is None or music_process.poll() is not None:
                 musicPath = "/Users/ashrafkhan/Downloads/mp3/sitaare.mp3"
                 say("Playing music")
                 music_process = subprocess.Popen(["afplay", musicPath])
             else:
                 say("Music is already playing")

         if "stop music" in query.lower():
             if music_process and music_process.poll() is None:
                 say("Stopping music")
                 music_process.terminate()
                 music_process = None
             else:
                 say("No music is playing")

         if "the time" in query:
             strftime = datetime.datetime.now().strftime("%I:%M %S")
             say(f"The time is {strftime}")

         if "open facetime" in query.lower():
             os.system("open /System/Applications/FaceTime.app")






