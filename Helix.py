# importing the required libraries - استيراد المكتبات المطلوبة
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import customtkinter as ctk
from tkinter import messagebox
import os, sys, json, ctypes

# إجبار ويندوز يدي البرنامج أيقونة مستقلة في شريط المهام
myappid = 'ahmed013python.helix.voiceassistant.2.0'
ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)

# دالة تحديد مسار الملفات جوه الـ exe
def resource_path(relative_path):
    base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base_path, relative_path)

# إعداد المظهر العام لـ CustomTkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# تهيئة محرك تحويل النص إلى كلام
engine = pyttsx3.init()

# ملف حفظ بيانات تسجيل الدخول
USER_DATA_FILE = "helix_user.json"
user_name = ""

# دالة التحدث
def speak(text):
    status_label.configure(text=f"Helix: {text}")
    root.update()
    engine.say(text)
    engine.runAndWait()

# دالة الاستماع للميكروفون
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        status_label.configure(text="🎙️ Listening... اتكلم دلوقتي", text_color="#f38ba8")
        root.update()
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5)
            command = recognizer.recognize_google(audio).lower()  # type: ignore[attr-defined]
            user_label.configure(text=f"🗣️ {user_name}: {command}")
            return command
        except sr.WaitTimeoutError:
            status_label.configure(text="⏳ مسمعتش صوت، اضغط الزرار وجرب تاني.", text_color="#f9e2af")
            return ""
        except:
            speak(f"Sorry {user_name}, I didn't understand that.")
            return ""

# دالة تشغيل أمر المساعد
def run_assistant():
    listen_btn.configure(state="disabled")
    command = listen()

    if not command:
        listen_btn.configure(state="normal")
        return

    if "time" in command:
        time_now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {time_now}")
    else:
        found = False
        for key, (site_name, url) in WEBSITES.items():
            if key in command:
                speak(f"Opening {site_name}")
                webbrowser.open(url)
                found = True
                break

        if not found:
            speak(f"Sorry {user_name}, I didn't understand that.")

    status_label.configure(text="✅ Ready! Click the button to speak.", text_color="#a6e3a1")
    listen_btn.configure(state="normal")

# قاموس المواقع (الأطول في الاسم فوق عشان ميحصلش تداخل)
WEBSITES = {
    "open codextron youtube channel": ("Codextron YouTube Channel", "https://youtube.com/@codextron"),
    "open codextron github": ("Codextron GitHub", "https://github.com/codextron-dev"),
    "open codextron facebook": ("Codextron Facebook", "https://www.facebook.com/thecodextron"),
    "open codextron": ("Codextron", "https://codextron.dev"),
    
    "open github account": ("your GitHub account", "https://github.com/ahmed013python"),
    "open github pages": ("GitHub Pages", "https://pages.github.com"),
    "open github1s": ("GitHub1s", "https://github1s.com"),
    "open github.dev": ("GitHub.dev", "https://github.dev"),
    "open github": ("GitHub", "https://github.com"),

    "open visual studio code": ("Visual Studio Code", "https://vscode.dev"),
    "open vs code": ("Visual Studio Code", "https://vscode.dev"),
    "open vscode": ("Visual Studio Code", "https://vscode.dev"),

    "open google": ("Google", "https://google.com"),
    "open youtube": ("YouTube", "https://youtube.com"),
    "open linkedin": ("LinkedIn", "https://linkedin.com"),
    "open facebook": ("Facebook", "https://facebook.com"),
    "open twitter": ("Twitter", "https://twitter.com"),
    "open instagram": ("Instagram", "https://instagram.com"),
    "open reddit": ("Reddit", "https://reddit.com"),
    "open stackoverflow": ("Stack Overflow", "https://stackoverflow.com"),
    "open stack overflow": ("Stack Overflow", "https://stackoverflow.com"),
    "open whatsapp": ("WhatsApp", "https://web.whatsapp.com"),
    "open classroom": ("Google Classroom", "https://classroom.google.com"),
    "open gmail": ("Gmail", "https://mail.google.com"),
    "open drive": ("Google Drive", "https://drive.google.com"),
    "open maps": ("Google Maps", "https://maps.google.com"),
    "open translate": ("Google Translate", "https://translate.google.com"),
    "open calendar": ("Google Calendar", "https://calendar.google.com"),
    "open news": ("Google News", "https://news.google.com"),
    "open photos": ("Google Photos", "https://photos.google.com"),
    "open docs": ("Google Docs", "https://docs.google.com"),
    "open sheets": ("Google Sheets", "https://sheets.google.com"),
    "open slides": ("Google Slides", "https://slides.google.com"),
    "open forms": ("Google Forms", "https://forms.google.com"),
    "open meet": ("Google Meet", "https://meet.google.com"),
    "open gemini": ("Google Gemini", "https://gemini.google.com"),
    "open bing": ("Bing", "https://bing.com"),
    "open yahoo": ("Yahoo", "https://yahoo.com"),
    "open duckduckgo": ("DuckDuckGo", "https://duckduckgo.com"),
    "open yandex": ("Yandex", "https://yandex.com"),
    "open baidu": ("Baidu", "https://baidu.com"),
    "open python.org": ("Python.org", "https://python.org"),
    "open python org": ("Python.org", "https://python.org"),
    "open stackexchange": ("Stack Exchange", "https://stackexchange.com"),
    "open quora": ("Quora", "https://quora.com"),
    "open repl.it": ("Replit", "https://replit.com"),
    "open replit": ("Replit", "https://replit.com"),
    "open render.com": ("Render.com", "https://render.com"),
    "open render": ("Render.com", "https://render.com"),
    "open netlify.com": ("Netlify.com", "https://netlify.com"),
    "open netlify": ("Netlify.com", "https://netlify.com"),
    "open vercel.com": ("Vercel.com", "https://vercel.com"),
    "open vercel": ("Vercel.com", "https://vercel.com"),
    "open gitlab": ("GitLab", "https://gitlab.com"),
    "open gitdiagram": ("GitDiagram", "https://gitdiagram.com"),
    "open hackclub": ("Hack Club", "https://hackclub.com"),
    "open hack club": ("Hack Club", "https://hackclub.com"),
    "open freecodecamp": ("FreeCodeCamp", "https://freecodecamp.org"),
    "open codecademy": ("Codecademy", "https://codecademy.com"),
    "open coursera": ("Coursera", "https://coursera.org"),
    "open pythoncompiler.io": ("PythonCompiler.io", "https://pythoncompiler.io"),
    "open python compiler": ("PythonCompiler.io", "https://pythoncompiler.io"),
    "open darkcode": ("DarkCode", "https://darkcodeit.com"),
    "open gitreverse": ("GitReverse", "https://gitreverse.com"),
    "open gitingest": ("GitIngest", "https://gitingest.com"),
    "open gitexplorer": ("GitExplorer", "https://gitexplorer.com"),
    "open deepwiki": ("DeepWiki", "https://deepwiki.com"),
}



# دالة حفظ بيانات المستخدم في ملف JSON
def save_user_data(name, email, password):
    data = {"name": name, "email": email, "password": password}
    with open(USER_DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

# دالة تسجيل الدخول لأول مرة
def sign_up():
    global user_name
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get().strip()

    if not name or not email or not password:
        messagebox.showwarning("Warning", "Please fill in all fields!")
        return

    save_user_data(name, email, password)
    user_name = name
    show_assistant_screen()

# دالة تسجيل الخروج
def logout():
    if os.path.exists(USER_DATA_FILE):
        os.remove(USER_DATA_FILE)
    assistant_frame.pack_forget()
    signup_frame.pack(pady=30, padx=30, fill="both", expand=True)

# دالة إظهار شاشة المساعد الرئيسية
def show_assistant_screen():
    signup_frame.pack_forget()
    assistant_frame.pack(pady=20, padx=20, fill="both", expand=True)
    welcome_title.configure(text=f"🎙️ HELIX — Welcome, {user_name}!")
    speak(f"Welcome back {user_name}! How can I help you today?")

# ================= إعداد الواجهة الرئيسية (CustomTkinter) =================
root = ctk.CTk()
root.title("Helix Voice Assistant v2.0")
root.geometry("500x480")
root.resizable(False, False)

try:
    root.iconbitmap(resource_path("helix.ico"))
except Exception:
    pass

# --- 1. شاشة تسجيل الدخول ---
signup_frame = ctk.CTkFrame(root, corner_radius=15)

ctk.CTkLabel(signup_frame, text="🚀 Sign up to Helix", font=ctk.CTkFont(size=22, weight="bold")).pack(pady=(25, 15))

name_entry = ctk.CTkEntry(signup_frame, placeholder_text="Enter your name", width=280, height=38, corner_radius=10)
name_entry.pack(pady=8)

email_entry = ctk.CTkEntry(signup_frame, placeholder_text="Enter your email", width=280, height=38, corner_radius=10)
email_entry.pack(pady=8)

password_entry = ctk.CTkEntry(signup_frame, placeholder_text="Enter your password", show="*", width=280, height=38, corner_radius=10)
password_entry.pack(pady=8)

ctk.CTkButton(signup_frame, text="Save & Start Helix", font=ctk.CTkFont(size=14, weight="bold"), width=200, height=40, corner_radius=10, command=sign_up).pack(pady=25)

# --- 2. شاشة المساعد الرئيسية ---
assistant_frame = ctk.CTkFrame(root, corner_radius=15)

welcome_title = ctk.CTkLabel(assistant_frame, text="🎙️ HELIX ASSISTANT", font=ctk.CTkFont(size=20, weight="bold"))
welcome_title.pack(pady=(20, 10))

# صندوق عرض الحالة والكلام
info_box = ctk.CTkFrame(assistant_frame, fg_color="#181825", corner_radius=12)
info_box.pack(pady=10, padx=20, fill="x")

status_label = ctk.CTkLabel(info_box, text="Ready!", font=ctk.CTkFont(size=13), text_color="#a6e3a1", wraplength=380)
status_label.pack(pady=(15, 5))

user_label = ctk.CTkLabel(info_box, text="Say: 'Open YouTube', 'Open GitHub account', or 'Time'", font=ctk.CTkFont(size=12, slant="italic"), text_color="#89b4fa")
user_label.pack(pady=(5, 15))

# زرار المايك الرئيسي
listen_btn = ctk.CTkButton(assistant_frame, text="🎤 Speak Command", font=ctk.CTkFont(size=15, weight="bold"), width=240, height=48, corner_radius=12, command=run_assistant)
listen_btn.pack(pady=20)

# زرار تسجيل الخروج الصغير تحت
logout_btn = ctk.CTkButton(assistant_frame, text="Log out / Reset Account", font=ctk.CTkFont(size=11), fg_color="transparent", border_width=1, text_color="#f38ba8", border_color="#f38ba8", width=150, height=28, command=logout)
logout_btn.pack(side="bottom", pady=15)

# فحص ذكي عند التشغيل: هل المستخدم مسجل قبل كده؟
if os.path.exists(USER_DATA_FILE):
    try:
        with open(USER_DATA_FILE, "r", encoding="utf-8") as f:
            saved_data = json.load(f)
            user_name = saved_data.get("name", "User")
        show_assistant_screen()
    except Exception:
        signup_frame.pack(pady=30, padx=30, fill="both", expand=True)
else:
    signup_frame.pack(pady=30, padx=30, fill="both", expand=True)

root.mainloop()
