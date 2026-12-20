import os
import requests
import speech_recognition as sr
import pyttsx3
import webbrowser
import subprocess
import datetime
import pyautogui
from dotenv import load_dotenv
load_dotenv()



def get_weather(city):
   api_key = os.getenv("OPENWEATHER_API_KEY")
   if not api_key:
      print("Weather API key not found")
      return
   url= "https://api.openweathermap.org/data/2.5/weather"
   params = {
      "q":city,
      "appid":api_key,
      "units":"metric"
   }
   try:
      response=requests.get(url,params=params,timeout = 10)
      data = response.json()
      if response.status_code == 200:
            temperature = data["main"]["temp"]
            condition = data["weather"][0]["description"]

            message = (
                f"The temperature in {city} is "
                f"{temperature} degrees Celsius, "
                f"with {condition}."
            )

            print(message)

            subprocess.run([
                "powershell",
                "-NoProfile",
                "-Command",
                "Add-Type -AssemblyName System.Speech; "
                f"(New-Object System.Speech.Synthesis.SpeechSynthesizer)"
                f".Speak('{message}')"
            ])

      else:
            print("Weather fetch nahi hua:", data.get("message", "Unknown error"))

   except requests.RequestException as error:
        print("Network error:", error)

def get_news():
   api_key = os.getenv("NEWS_API_KEY")
   if not api_key:
      print("API NOT FOUND")
      return
   url = "https://newsapi.org/v2/top-headlines"
   params = {
      "country":"us",
      "apiKey":api_key,
      "pageSize":5
   }

   try:
      response = requests.get(url,params=params,timeout=10)
      data = response.json()
      if response.status_code==200 and data.get("status")=="ok":
         
         articles = data.get("articles",[])

         if not articles:
            print("No headlines found")
            return
         print("Here are Today's headlines")
         for i,article in enumerate(articles,start=1):
            title = article.get("title")
            if title:
               print(f"{i}.{title}")
               safe_title = title.replace("'", "''")

               subprocess.run([
               "powershell",
               "-NoProfile",
               "-Command",
               "Add-Type -AssemblyName System.Speech; "
               "$speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
               f"$speak.Speak('{safe_title}')"
               ])

      else:
            print("news error",data.get("messages","unknown error"))
   except requests.RequestException as error:
      print("network error:",error)         


def processCommand(command):
    if "open google" in command.lower():
        webbrowser.open("https://www.google.com")
    elif "open youtube" in command.lower():
        webbrowser.open("https://www.youtube.com")
    elif "open github" in command.lower():
        webbrowser.open("https://www.github.com")
    elif "open linkedin" in command.lower():
        webbrowser.open("https://www.linkedin.com")
    elif "open stackoverflow" in command.lower():
        webbrowser.open("https://stackoverflow.com")
    elif "open instagram" in command.lower():
        webbrowser.open("https://www.instagram.com")
    elif "open gmail" in command.lower():
        webbrowser.open("https://mail.google.com")

    elif "hulk" in command.lower():
        subprocess.run([
            "powershell",
            "-NoProfile",
            "-Command",
            "Add-Type -AssemblyName System.Speech; "
            "(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('HULK, the strongest Avenger!')"
        ])
        webbrowser.open("https://en.wikipedia.org/wiki/Hulk_(character)") 
    elif "iron man" in command.lower():
     subprocess.run([
        "powershell",
        "-NoProfile",
        "-Command",
        "Add-Type -AssemblyName System.Speech; "
        "(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('Iron Man, genius, billionaire, playboy, philanthropist')"
    ])
     webbrowser.open("https://en.wikipedia.org/wiki/Iron_Man") 
    elif "thor" in command.lower():
     subprocess.run([
        "powershell",
        "-NoProfile",
        "-Command",
        "Add-Type -AssemblyName System.Speech; "
        "(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('Thor, the God of Thunder!')"
    ])
     webbrowser.open("https://en.wikipedia.org/wiki/Thor_(Marvel_Comics)")
    elif "captain america" in command.lower():
     subprocess.run([
        "powershell",
        "-NoProfile",
        "-Command",
        "Add-Type -AssemblyName System.Speech; "
        "(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('Captain America, the first Avenger!')"
    ])
     webbrowser.open("https://en.wikipedia.org/wiki/Captain_America")
    elif "black widow" in command.lower():
     subprocess.run([
        "powershell",
        "-NoProfile",
        "-Command",
        "Add-Type -AssemblyName System.Speech; "
        "(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('Black Widow, the deadly spy!')"
    ])
     webbrowser.open("https://en.wikipedia.org/wiki/Black_Widow_(Natasha_Romanoff)")
    elif "hawkeye" in command.lower():
     subprocess.run([
        "powershell",
        "-NoProfile",
        "-Command",
        "Add-Type -AssemblyName System.Speech; "
        "(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('Hawkeye, the master archer!')"
    ])
     webbrowser.open("https://en.wikipedia.org/wiki/Hawkeye_(Clint_Barton)")
    elif "spider-man" in command.lower():
     subprocess.run([
        "powershell",
        "-NoProfile",
        "-Command",
        "Add-Type -AssemblyName System.Speech; "
        "(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('Spider-Man, the friendly neighborhood hero!')"
    ])
     webbrowser.open("https://en.wikipedia.org/wiki/Spider-Man") 
    elif "ronaldo" in command.lower():
     subprocess.run([
        "powershell",
        "-NoProfile",
        "-Command",
        "Add-Type -AssemblyName System.Speech; "
        "(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('Cristiano Ronaldo, A red devil!')"
    ])
     webbrowser.open("https://en.wikipedia.org/wiki/Cristiano_Ronaldo")

    elif "search" in command.lower():
     search_query = command.lower().replace("search", "").strip()
    
     if search_query:
        webbrowser.open(
            "https://www.google.com/search?q=" +
            search_query.replace(" ", "+"))
    elif "play" in command.lower():
       search_query = command.lower().replace("play", "").strip()
       if search_query:
        subprocess.run([
            "powershell",
            "-NoProfile",
            "-Command",
            "Add-Type -AssemblyName System.Speech; "
            f"(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('Playing {search_query} on YouTube.')"
        ])
        webbrowser.open(
            "https://www.youtube.com/results?search_query=" +
            search_query.replace(" ", "+"))
        
    elif "time" in command.lower():
       current_time = datetime.datetime.now().strftime("%I:%M %p")
       subprocess.run([
            "powershell",
            "-NoProfile",
            "-Command",
            "Add-Type -AssemblyName System.Speech; "
            f"(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('The current time is {current_time}.')"
        ])
    elif "date" in command.lower():
       current_date = datetime.datetime.now().strftime("%d %B %Y") 
       subprocess.run([
          "powershell",
          "-NoProfile",
          "-Command",
          "Add-Type -AssemblyName System.Speech; "
          f"(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('Today is {current_date}')"
       ]) 

    elif "open notepad" in command.lower():
       subprocess.Popen("notepad.exe")  
    elif "open calculator" in command.lower():
       subprocess.Popen("calc.exe")     
    elif "open paint" in command.lower():
       subprocess.Popen("mspaint.exe") 

    elif  "open spotify" in command.lower():
       subprocess.Popen(["cmd","/c",'start',"","spotify:"]) 
       print("Opening spotify sir") 
    elif "pause music" in command.lower() or "resume music" in command.lower():
       pyautogui.press("playpause") 
       print("Music paused or resumed,sir")
    elif "volume up" in command.lower():
       pyautogui.press("volume up")
       print("volume increased , sir")
    elif "volumme down" in command.lower():
       pyautogui.press("volume down")
       print("volume decreased , sir")   
    
    elif "weather in" in command.lower():
       city = command.lower().split("weather in",1)[1].strip()
       if city:
          get_weather(city)
       else:
          print("please tell me city name, sir ")

    elif "news" in command.lower():
       get_news() 


      
   

        
recogniser = sr.Recognizer()
mic = sr.Microphone()
recogniser.pause_threshold = 0.4
recogniser.non_speaking_duration = 0.3
recogniser.phrase_threshold = 0.2
engine = pyttsx3.init()

engine.say("Initializing Jarvis..")
engine.runAndWait()

while True:

    with mic as source:
        recogniser.pause_threshold = 0.4
        recogniser.non_speaking_duration = 0.3
        print("Listening...")
        audio = recogniser.listen(source)
        print("Recognizing...")

    try:
        command = recogniser.recognize_google(audio)
        print("You said:", command)

        if "jarvis" in command.lower():
           
            print("JARVIS ACTIVATED!")

            subprocess.run([
             "powershell",
             "-NoProfile",
             "-Command",
             "Add-Type -AssemblyName System.Speech; "
             "(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('Yes sir')"
             ])

            with mic as source:
                print("Listening for your command...")
                audio = recogniser.listen(source,phrase_time_limit=5)
                print("Recognizing your command...")
            command = recogniser.recognize_google(audio)
            print("You said:", command)
            processCommand(command)    

    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")

    except sr.RequestError:
        print("Speech recognition service is unavailable.")