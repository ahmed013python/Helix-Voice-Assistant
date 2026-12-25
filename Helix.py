#importing the required libraries - استيراد المكتبات المطلوبة
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

#initializing the text-to-speech engine - تهيئة محرك تحويل النص إلى كلام
engine = pyttsx3.init()

#authentication and user input - المصادقة وإدخال المستخدم
print("sign up to helix")

name = input("Enter your name: \n ")
email = input("Enter your email: \n ")
password = input("Enter your password: \n ")

# displaying the welcome message - عرض رسالة الترحيب
print("-----------------------------------------------------------------------")
print(f"Hello {name}! I am Helix, your personal assistant. How can I help you today?")
print("-----------------------------------------------------------------------")

# defining the speak function - تعريف دالة التحدث
def speak(text):
    engine.say(text)
    engine.runAndWait()

# defining the listen function - تعريف دالة الاستماع
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio).lower()
        print(f"{name} said: {command}")
        return command
    except:
        print(f"Sorry {name}, I didn't understand that.")
        return ""
# main loop - الحلقة الرئيسية
command = listen()

# responding to user commands - الاستجابة لأوامر المستخدم
if "time" in command:
    time_now = datetime.datetime.now().strftime("%H:%M:%S")
    speak(f"The current time is {time_now}")

elif "open google" in command:
    speak("Opening Google")
    webbrowser.open("https://www.google.com")
elif "open github" in command:
    speak("Opening GitHub")
    webbrowser.open("https://www.github.com")
elif "open github account" in command:
    speak("Opening your GitHub account")
    webbrowser.open("https://github.com/ahmed013python")
elif "open youtube" in command:
    speak("Opening YouTube")
    webbrowser.open("https://www.youtube.com")
elif "open linkedin" in command:
    speak("Opening LinkedIn")
    webbrowser.open("https://www.linkedin.com")
else:
    speak(f"Sorry {name}, I didn't understand that.")