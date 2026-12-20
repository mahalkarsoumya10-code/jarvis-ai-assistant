import os
import requests
import speech_recognition as sr
import webbrowser
import subprocess
import datetime
import pyautogui
from google import genai
from google.genai import types
import threading
import json
import webview
from dotenv import load_dotenv
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
window = None


def update_hud(state, text=""):
    if window:
        safe_text = json.dumps(text)
        window.evaluate_js(f"setState('{state}', {safe_text})")

def set_hud_mode(mode):
  if window:
    window.evaluate_js(f"setMode('{mode}')")


def add_hud_log(sender, text):
  if window:
    safe_text = json.dumps(text)
    window.evaluate_js(f"addLog('{sender}', {safe_text})")

def speak(text):
    update_hud("speaking", text)
    safe_text = text.replace("'", "''")

    subprocess.run([
        "powershell",
        "-NoProfile",
        "-Command",
        "Add-Type -AssemblyName System.Speech; "
        "$speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        f"$speak.Speak('{safe_text}')"
    ])

def ask_ai(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=(
                    "You are Jarvis, a smart voice assistant. "
                    "Give short, crisp answers in 1 to 2 sentences without markdown or emojis."
                )
            ),
        )
        return response.text
    except Exception as e:
        print(f"Error asking AI: {e}")
        return "Sorry, I encountered an error while processing your request."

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

            speak(message)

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
            speak("No headlines found")
            return
         speak("Here are Today's headlines")
         for i,article in enumerate(articles,start=1):
            title = article.get("title")
            if title:
               print(f"{i}.{title}")
               safe_title = title.replace("'", "''")

               speak(title)

      else:
            speak("news error")
            speak(data.get("messages","unknown error"))
   except requests.RequestException as error:
      print("network error:",error)         

def close_program(program):
    programs = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "paint": "mspaint.exe",
        "spotify": "spotify.exe",
        "google": "chrome.exe",
        "edge": "msedge.exe",
        "vs code": "Code.exe",
        "vscode": "Code.exe",
        "file explorer": "explorer.exe"
    }
    if program in programs:
       process = programs[program]
       result = subprocess.run(
           ["taskkill", "/IM", process],
           capture_output=True,
            text = True
       )
       if result.returncode == 0:
           speak(f"closing {program} sir.")
       else:
           speak(f"Could not close {program}. It may not be running.")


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
    
    elif "search" in command.lower():
     search_query = command.lower().replace("search", "").strip()
    
     if search_query:
        webbrowser.open(
            "https://www.google.com/search?q=" +
            search_query.replace(" ", "+"))
    elif "play" in command.lower():
       search_query = command.lower().replace("play", "").strip()
       if search_query:
        speak(f"Playing {search_query} on YouTube.")
        webbrowser.open(
            "https://www.youtube.com/results?search_query=" +
            search_query.replace(" ", "+"))
        
    elif "time" in command.lower():
       current_time = datetime.datetime.now().strftime("%I:%M %p")
       speak(f"The current time is {current_time}.")
    elif "date" in command.lower():
       current_date = datetime.datetime.now().strftime("%d %B %Y") 
       speak(f"Today is {current_date}.")

    elif "open notepad" in command.lower():
       subprocess.Popen("notepad.exe") 
       speak("Opening notepad, sir.") 
    elif "open calculator" in command.lower():
       subprocess.Popen("calc.exe")     
       speak("Opening calculator, sir.")
    elif "open paint" in command.lower():
       subprocess.Popen("mspaint.exe") 
       speak("Opening paint, sir.")
    elif "open vs code" in command.lower() or "open vscode" in command.lower():
       subprocess.Popen("code")
       speak("Opening Visual Studio Code, sir.")

    elif  "open spotify" in command.lower():
       subprocess.Popen(["cmd","/c",'start',"","spotify:"]) 
       speak("Opening spotify sir") 
    elif "pause music" in command.lower() or "resume music" in command.lower():
       pyautogui.press("playpause") 
       speak("Music paused or resumed,sir")
    elif "volume up" in command.lower():
       pyautogui.press("volumeup")
       print("volume increased , sir")
    elif "volume down" in command.lower():
       pyautogui.press("volumedown")
       print("volume decreased , sir")   
    
    elif "weather in" in command.lower():
       city = command.lower().split("weather in",1)[1].strip()
       if city:
          get_weather(city)
       else:
          print("please tell me city name, sir ")

    elif "news" in command.lower():
       get_news() 
 
    elif command.lower().startswith("close"):
       program = command.lower().replace("close", "",1).strip()
       close_program(program)
    elif "dashboard mode" in command.lower():
      set_hud_mode("dashboard")
      speak("Switching to dashboard mode, sir.")
    elif "orb mode" in command.lower() or "minimal mode" in command.lower():
      set_hud_mode("orb")
      speak("Switching to minimal orb mode, sir.")
    elif "reactor mode" in command.lower():
      set_hud_mode("reactor")
      speak("Switching to arc reactor mode, sir.")   
    else:
        print("Thinking...")
        update_hud("thinking",f'YOU: {command}')
        answer = ask_ai(command)
        print("Jarvis:", answer)
        add_hud_log("user", command)
        add_hud_log("jarvis", answer)
        speak(answer)

        
recogniser = sr.Recognizer()
mic = sr.Microphone()
recogniser.energy_threshold = 300
recogniser.dynamic_energy_threshold = True
recogniser.dynamic_energy_adjustment_damping = 0.15
recogniser.dynamic_energy_ratio = 1.5
recogniser.pause_threshold = 0.6
recogniser.non_speaking_duration = 0.4
recogniser.phrase_threshold = 0.2

def run_jarvis_loop():
    speak("Initializing Jarvis..")
    print("calibrating microphone...")
    with mic as source:
        recogniser.adjust_for_ambient_noise(source, duration=1)
        print("Microphone calibrated")

    update_hud("idle", "Say 'Jarvis' to activate...")

    while True:
        with mic as source:
            recogniser.pause_threshold = 0.8
            recogniser.non_speaking_duration = 0.5
            print("Listening...")
            audio = recogniser.listen(source)
            print("Recognizing...")

        try:
            command = recogniser.recognize_google(audio , language="en-IN")
            print("You said:", command)

            if "jarvis" in command.lower() or command.lower().strip() == "jar":
                print("JARVIS ACTIVATED!")
                update_hud("listening", "Yes sir, listening...")
                speak("yes sir")

                with mic as source:
                    print("Listening for your command...")
                    audio = recogniser.listen(source, phrase_time_limit=7)
                    print("Recognizing your command...")
                command = recogniser.recognize_google(audio , language="en-IN")
                print("You said:", command)
                processCommand(command)
                update_hud("idle", "Say 'Jarvis' to activate...")

        except sr.UnknownValueError:
            print("Sorry, I could not understand the audio.")
        except sr.RequestError:
            print("Speech recognition service is unavailable.")
            update_hud("idle", "Speech service unavailable.")

if __name__ == "__main__":
    html_path = os.path.abspath("hud.html")
    window = webview.create_window(
        "J.A.R.V.I.S.",
        url=f"file://{html_path}",
        width=680,
        height=560,
        background_color="#020610",
    )
    threading.Thread(target=run_jarvis_loop, daemon=True).start()
    webview.start()