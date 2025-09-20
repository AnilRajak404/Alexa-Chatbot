import speech_recognition as sr
from gtts import gTTS
import playsound
import os
import webbrowser
import wikipedia
import sys
import time
import openai
import requests

# ✅ Music Library
class MusicLibrary:
    def __init__(self):
        self.music = {
            "shape of you": "https://youtu.be/JGwWNGJdvx8",
            "despacito": "https://youtu.be/kJQP7kiw5Fk",
            "see you again": "https://youtu.be/RgKAFK5djSk",
            "believer": "https://youtu.be/7wtfhZwyrcc"
        }

music_library = MusicLibrary()

# ✅ Always open in Google Chrome
def open_in_chrome(url):
    """Force open URL in Google Chrome"""
    try:
        if os.name == "nt":  # Windows
            chrome_path = "C:/Program Files/Google/Chrome/Application/chrome.exe %s"
        elif sys.platform == "darwin":  # macOS
            chrome_path = "open -a /Applications/Google\\ Chrome.app %s"
        else:  # Linux
            chrome_path = "/usr/bin/google-chrome %s"

        webbrowser.get(chrome_path).open(url, new=2)
    except Exception as e:
        print(f"Error opening in Chrome: {e}")
        speak("Sorry, I couldn't open Chrome")

# ✅ Speak Function
def speak(text):                         
    print("Alexa said:", text)
    tts = gTTS(text=text, lang="en", slow=False)
    filename = "her_voice.mp3"
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)

# ✅ Listener
recognizer = sr.Recognizer()
def listen(timeout=5, phrase_time_limit=5):
    try:
        with sr.Microphone() as source:
            print("Listening... (Speak now)")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            recognizer.energy_threshold = 400
            recognizer.dynamic_energy_threshold = True
            
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            try:
                command = recognizer.recognize_google(audio, language="en-in")
                print("You said:", command)
                return command.lower()
            except sr.UnknownValueError:
                print("Sorry, I could not understand what you said.")
                return ""
            except sr.RequestError:
                print("Sorry, my speech service is not available.")
                return ""
    except sr.WaitTimeoutError:
        print("No speech detected within timeout period")
        return ""
    except Exception as e:
        print(f"Unexpected error: {e}")
        return ""

# ✅ Commands
def myCommand(c):
    if not c:
        return False

    if "instagram" in c:
        open_in_chrome("https://instagram.com")
        speak("Opening Instagram")
        return True

    elif "youtube" in c:
        open_in_chrome("https://youtube.com")
        speak("Opening YouTube")
        return True

    elif "chat gpt" in c or "chatgpt" in c:
        open_in_chrome("https://chat.openai.com/")
        speak("Opening ChatGPT")
        return True

    elif "email" in c or "gmail" in c:
        open_in_chrome("https://mail.google.com/")
        speak("Opening Gmail")
        return True

    elif "github" in c:
        open_in_chrome("https://github.com/")
        speak("Opening GitHub")
        return True

    elif "linkedin" in c:
        open_in_chrome("https://www.linkedin.com/")
        speak("Opening LinkedIn")
        return True

    elif "google" in c or "search" in c:
        speak("What should I search for?")
        topic = listen(timeout=8, phrase_time_limit=8)
        if topic:
            open_in_chrome(f"https://www.google.com/search?q={topic}")
            speak(f"Searching for {topic} on Google")
        else:
            speak("I didn't catch what you want to search for")
        return True

    elif "play" in c:
        song = c.replace("play", "", 1).strip()
        if song and song in music_library.music:
            link = music_library.music[song]
            open_in_chrome(link)
            speak(f"Playing {song}")
        else:
            speak("That song is not in your playlist")
        return True

    elif "exit" in c or "quit" in c or "goodbye" in c:
        speak("Goodbye! Have a nice day")
        sys.exit(0)

    return False

# ✅ Main
if __name__ == "__main__":
    speak("Activating Alexa...")
    print("Alexa is now active. Say 'Alexa' to wake me up!")

    while True:
        try:
            command = listen(timeout=3, phrase_time_limit=3)
            if command and "alexa" in command:
                speak("Yes Boss? How can I help you?")
                command = listen(timeout=10, phrase_time_limit=10)
                if command:
                    command_processed = myCommand(command)
                    if not command_processed:
                        speak("I didn't understand that command. Say 'help' for available commands")
                time.sleep(1)
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(1)
