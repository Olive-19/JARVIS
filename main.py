import speech_recognition as sr
import pyttsx3
import webbrowser
import musicLibrary
import requests
import pygame
import openai
import os
from google import genai
from gtts import gTTS

recognizer = sr.Recognizer()
# engine = pyttsx3.init()
client = genai.Client(api_key="your-api-key")
newsapi = "your-news-api-key"
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def speak2(text):
   tts = gTTS(text)
   tts.save("temp.mp3")

   # Initialize Pygame mixer
   pygame.mixer.init()

   # Load the MP3 file
   pygame.mixer.music.load("temp.mp3")

   # Play the mp3 file
   pygame.mixer.music.play()

   # Keep the program running until the music stops playing
   while pygame.mixer.music.get_busy():
       pygame.time.Clock().tick(10)

   pygame.mixer.music.unload()
   os.remove("temp.mp3")
def aiProcess(command):
    response = client.models.generate_content(
       model = "gemini-2.5-flash",
       contents = command,
       config = genai.types.GenerateContentConfig(
          system_instruction = "You are a virtual assistant named JARVIS skilled in general tasks like Alexa and Google Cloud. Give small responses. Skip introduction."
       )
    )
    return(response.text)
def processCommand(c):
   if("open code with harry" in c.lower()):
      print("JARVIS: Opening code with harry's website")
      speak("opening code with harry's website")
      webbrowser.open("https://codewithharry.com")

   elif("open striver" in c.lower()):
      print("JARVIS: Opening take u forward")
      speak("opening take you forward")
      webbrowser.open("https://takeuforward.org")

   elif("open dsa" in c.lower()):
      print("JARVIS: Opening leetcode")
      speak("opening leetcode")
      webbrowser.open("https://leetcode.com")

   elif("open hacker" in c.lower()):
      print("JARVIS: Opening hackerrank")
      speak("opening hacker rank")
      webbrowser.open("https://hackerrank.com")

   elif("open github" in c.lower()):
      print("JARVIS: Opening GitHub")
      speak("opening github")
      webbrowser.open("https://github.com")

   elif("open linkedin" in c.lower()):
      print("JARVIS: Opening LinkedIn")
      speak("opening linkedin")
      webbrowser.open("https://linkedin.com")

   elif("open slcm portal" in c.lower()):
      print("JARVIS: Opening SLCM Portal")
      speak("opening slcm portal")
      webbrowser.open("https://mujslcm.jaipur.manipal.edu")

   elif("open lms portal" in c.lower()):
      print("JARVIS: Opening LMS Portal")
      speak("opening lms portal")
      webbrowser.open("https://mujlms.manipal.edu/")

   elif("open coursera" in c.lower()):
      print("JARVIS: Opening Coursera")
      speak("opening coursera")
      webbrowser.open("https://coursera.org")

   elif ("open google" in c.lower()):
          print("JARVIS: Opening Google")
          speak("opening google")
          webbrowser.open("https://google.com")

   elif ("open youtube" in c.lower()):
          print("JARVIS: Opening Youtube")
          speak("opening youtube")
          webbrowser.open("https://youtube.com")

   elif ("open instagram" in c.lower()):
          print("JARVIS: Opening Instagram")
          speak("opening instagram")
          webbrowser.open("https://instagram.com")

   elif("open facebook" in c.lower()):
          print("JARVIS: Opening Facebook")
          speak("opening facebook")
          webbrowser.open("https://facebook.com")

   elif("open typing speed test" in c.lower()):
       print("JARVIS: Opening MonkeyType")
       speak("opening monkey type")
       webbrowser.open("https://monkeytype.com")

   elif("open typing" in c.lower()):
       print("JARVIS: Opening Typing.com")
       speak("opening typing.com")
       webbrowser.open("https://typing.com")

   elif (c.lower().startswith("play")):
     print("JARVIS: Playing...")
     speak("Playing")
     song = c.lower().split(" ")[1]
     link = musicLibrary.music[song]
     webbrowser.open(link)

   elif("headlines" in c.lower()):
       r = requests.get(f"https://eventregistry.org/api/v1/article/getArticles?apiKey={newsapi}&keyword=AI&keyword=Science&keyword=Engineer&keyword=Computer&keyword=Tech&keyword=Research&keyword=Student&keyword=college&keyword=Education&keyword=Job&keywordOper=or&lang=eng&lang=urd&articlesCount=3&resultType=articles")
       data = r.json()

       articles = data.get("articles", {}).get("results", [])
       if articles:
          speak("Sure")
          print("JARVIS: Sure")
          print("\n***** HEADLINES *****")
          for article in articles:
             speak(article.get("title"))
             print(article.get("title"))
       else:
           titles = []
           print(f"API Error: {data.get('message', 'Failed to retrieve data')}")
#    print(c)
#    pass
   else:
       # Let Gemeni handle the request
       output = aiProcess(c)
       speak(output)
       print(f"JARVIS: {output}")

if __name__ == "__main__":
    speak("Initializing Jarvis.....")
    print("***** J.A.R.V.I.S *****")
    print("Just A Rather Very Intelligent System")
    print("\n")
    print("Recognizing.....")
    while True:
    # Listen for the wake word "Jarvis"
    # Obtain audio from the microphone
     r = sr.Recognizer()
     try:
      with sr.Microphone() as source:
      #  print("Listening.....")
       audio = r.listen(source)
       word = r.recognize_google(audio)
       if(word.lower() == "jarvis"):
        speak("Yeah")
      # Listen for the command
        with sr.Microphone() as source:
         print("\n..... JARVIS activated .....\n")
         speak("JARVIS activated")
         print("\nListening...\n")
         audio = r.listen(source)
         command = r.recognize_google(audio)
         print(f"User: {command}")
         processCommand(command)

     except Exception as e:
        print("Error\n")

       
    