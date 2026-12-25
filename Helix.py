# importing the required libraries - استيراد المكتبات المطلوبة
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import tkinter as tk
from tkinter import messagebox

# initializing the text-to-speech engine - تهيئة محرك تحويل النص إلى كلام
engine = pyttsx3.init()

# defining the speak function - تعريف دالة التحدث
def speak(text):
    status_label.config(text=f"Helix: {text}")
    root.update()  # تحديث الشاشة عشان الكلام يظهر قبل ما يتكلم
    engine.say(text)
    engine.runAndWait()

# defining the listen function - تعريف دالة الاستماع
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        status_label.config(text="Listening... 🎙️")
        root.update()
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio).lower()  # type: ignore[attr-defined]
        user_label.config(text=f"{user_name} said: {command}")
        return command
    except:
        speak(f"Sorry {user_name}, I didn't understand that.")
        return ""

# responding to user commands - الاستجابة لأوامر المستخدم
def run_assistant():
    command = listen()
    if not command:
        status_label.config(text="Ready! Click the button to speak.")
        return

    if "time" in command:
        time_now = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The current time is {time_now}")

    elif "open github account" in command:
        speak("Opening your GitHub account")
        webbrowser.open("https://github.com/ahmed013python")

    elif "open github" in command:
        speak("Opening GitHub")
        webbrowser.open("https://www.github.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open linkedin" in command:
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")

    else:
        speak(f"Sorry {user_name}, I didn't understand that.")

    status_label.config(text="Ready! Click the button to speak.")

# authentication and login function - دالة تسجيل الدخول
def sign_up():
    global user_name
    user_name = name_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get().strip()

    if not user_name or not email or not password:
        messagebox.showwarning("Warning", "Please fill in all fields!")
        return

    # إخفاء شاشة التسجيل وإظهار شاشة المساعد
    signup_frame.pack_forget()
    assistant_frame.pack(fill=tk.BOTH, expand=True)
    speak(f"Hello {user_name}! I am Helix, your personal assistant. How can I help you today?")

# ================= GUI Setup - إعداد الواجهة =================
root = tk.Tk()
root.title("Helix Voice Assistant")
root.geometry("450x420")
root.configure(bg="#1e1e2e")

user_name = ""

# --- شاشة تسجيل الدخول (نفس مدخلات كودك) ---
signup_frame = tk.Frame(root, bg="#1e1e2e")
signup_frame.pack(pady=30)

tk.Label(signup_frame, text="Sign up to Helix", font=("Arial", 18, "bold"), bg="#1e1e2e", fg="#89b4fa").pack(pady=10)

tk.Label(signup_frame, text="Enter your name:", bg="#1e1e2e", fg="white").pack()
name_entry = tk.Entry(signup_frame, width=30, font=("Arial", 11))
name_entry.pack(pady=5)

tk.Label(signup_frame, text="Enter your email:", bg="#1e1e2e", fg="white").pack()
email_entry = tk.Entry(signup_frame, width=30, font=("Arial", 11))
email_entry.pack(pady=5)

tk.Label(signup_frame, text="Enter your password:", bg="#1e1e2e", fg="white").pack()
password_entry = tk.Entry(signup_frame, width=30, font=("Arial", 11), show="*")
password_entry.pack(pady=5)

tk.Button(signup_frame, text="Start Helix 🚀", font=("Arial", 12, "bold"), bg="#a6e3a1", fg="black", width=18, command=sign_up).pack(pady=20)

# --- شاشة المساعد الرئيسية ---
assistant_frame = tk.Frame(root, bg="#1e1e2e")

tk.Label(assistant_frame, text="🎙️ HELIX", font=("Arial", 22, "bold"), bg="#1e1e2e", fg="#89b4fa").pack(pady=20)

status_label = tk.Label(assistant_frame, text="Ready!", font=("Arial", 11), bg="#1e1e2e", fg="#f9e2af", wraplength=400)
status_label.pack(pady=15)

user_label = tk.Label(assistant_frame, text="", font=("Arial", 10, "italic"), bg="#1e1e2e", fg="#a6e3a1")
user_label.pack(pady=5)

listen_btn = tk.Button(assistant_frame, text="🎤 Speak Command", font=("Arial", 13, "bold"), bg="#89b4fa", fg="black", width=20, pady=8, command=run_assistant)
listen_btn.pack(pady=25)

root.mainloop()
