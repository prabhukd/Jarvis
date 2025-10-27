import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from google import genai


recogniser=sr.Recognizer()
engine=pyttsx3.init()
newsapi="deb911314b2e4532b54e1174e2ac91b9"


def speak(text):
    engine.say(text)
    engine.runAndWait()


def aiProcess(command):
   client = genai.Client(api_key="AIzaSyB7djZBKsxRqn6nIanmSyqwAuRp3f5cl6o")

   response = client.models.generate_content(
      model="gemini-2.0-flash", contents="command"
   )
   return (response.text)



def processCommand(c):
   if "open google" in c.lower():
      webbrowser.open("https://google.com")
   elif "open youtube" in c.lower():
      webbrowser.open("https://youtube.com")   
   
   elif "open linkedin" in c.lower():
      webbrowser.open("https://linkedin.com") 

   elif c.lower().startswith("play"):
      song=c.lower().split(" ")[1]
      link=musicLibrary.music[song]
      webbrowser.open(link)

   elif "news" in c.lower():
      r=requests.get("https://newsapi.org/v2/top-headlines?country=in&apiKey=newsapi")
      
      if r.status_code==200:
         data=r.json()
         articles=data.get('articles',[])
         for article in articles:
            speak(article['title'])


   else:
      output=aiProcess(c)
      speak(output)
         

if __name__ == "__main__":
    speak("Initializing Jarvis..... ")
    while True:
        r=sr.Recognizer()

        print ("recognizing...")
        try:
            with sr.Microphone() as source:
              print("Listening......")
              audio=r.listen(source,timeout=2,phrase_time_limit=1)
            command=r.recognize_google(audio)
            if(command.lower()=="jarvis"):
                speak("Ya")
                with sr.Microphone() as source:
                  print("Jarvis Active......")
                  audio=r.listen(source)
                  command=r.recognize_google(audio)

                  processCommand(command)

        except Exception as e:
            print("Error; {0}".format(e))
