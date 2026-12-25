import tkinter as tk
from tkinter import scrolledtext, messagebox
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import threading

# تهيئة محرك الصوت
engine = pyttsx3.init()

# دالة التحدث (بتشتغل في Thread منفصل عشان الواجهة متهنجش)
def speak(text):
    log_message(f"Helix: {text}\n", "helix")
    def run_speech():
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=run_speech, daemon=True).start()

# دالة طباعة الرسائل في شاشة المحادثة
def log_message(message, sender="system"):
    chat_box.config(state=tk.NORMAL)
    chat_box.insert(tk.END, message, sender)
    chat_box.see(tk.END)
    chat_box.config(state=tk.DISABLED)

# دالة تنفيذ الأوامر
def process_command(command):
    user_name = name_var.get() or "User"
    
    if "time" in command:
        time_now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {time_now}")

    elif "open github account" in command:
        speak("Opening your GitHub account")
        webbrowser.open("https://github.com")

    elif "open github" in command:
        speak("Opening GitHub")
        webbrowser.open("https://github.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in command:
        speak("Opening LinkedIn")
        webbrowser.open("https://linkedin.com")

    else:
        speak(f"Sorry {user_name}, I didn't understand that.")

# دالة الاستماع للمايكروفون
def start_listening():
    user_name = name_var.get().strip()
    if not user_name:
        messagebox.showwarning("تنبيه", "اكتب اسمك الأول فوق عشان هيليكس يعرفك!")
        return

    listen_btn.config(text="🎙️ بسمعك دلوقتي... اتكلم", bg="#f38ba8", state=tk.DISABLED)
    status_label.config(text="الحالة: جاري الاستماع...", fg="#f38ba8")

    def listen_thread():
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            try:
                audio = recognizer.listen(source, timeout=5)
                command = recognizer.recognize_google(audio).lower()
                log_message(f"{user_name}: {command}\n", "user")
                process_command(command)
            except sr.WaitTimeoutError:
                log_message("System: مسمعتش صوت، جرب تدوس على الزرار تاني.\n", "system")
            except sr.UnknownValueError:
                speak(f"Sorry {user_name}, I couldn't hear you clearly.")
            except sr.RequestError:
                speak("Sorry, there is an internet or service issue.")
            finally:
                # ترجيع الزرار لحالته الطبيعية
                listen_btn.config(text="🎤 اضغط واتكلم مع هيليكس", bg="#89b4fa", state=tk.NORMAL)
                status_label.config(text="الحالة: جاهز", fg="#a6e3a1")

    threading.Thread(target=listen_thread, daemon=True).start()

# دالة الترحيب أول ما تكتب اسمك وتدوس دخول
def welcome_user():
    user_name = name_var.get().strip()
    if not user_name:
        messagebox.showwarning("تنبيه", "من فضلك اكتب اسمك!")
        return
    login_frame.pack_forget()
    main_frame.pack(fill=tk.BOTH, expand=True)
    speak(f"Hello {user_name}! I am Helix, your personal assistant. How can I help you today?")

# ================= إعداد الواجهة الرئيسية =================
root = tk.Tk()
root.title("Helix Voice Assistant - GUI")
root.geometry("520x580")
root.configure(bg="#1e1e2e")
root.resizable(False, False)

name_var = tk.StringVar()

# --- شاشة تسجيل الدخول البسيطة ---
login_frame = tk.Frame(root, bg="#1e1e2e")
login_frame.pack(expand=True)

tk.Label(login_frame, text="🤖 أهلاً بيك في هيليكس", font=("Arial", 20, "bold"), bg="#1e1e2e", fg="#89b4fa").pack(pady=10)
tk.Label(login_frame, text="اكتب اسمك عشان نبدأ:", font=("Arial", 12), bg="#1e1e2e", fg="#cdd6f4").pack(pady=5)

name_entry = tk.Entry(login_frame, textvariable=name_var, font=("Arial", 13), width=25, bg="#313244", fg="white", insertbackground="white", bd=0, justify="center")
name_entry.pack(pady=10, ipady=6)

start_btn = tk.Button(login_frame, text="دخول 🚀", font=("Arial", 12, "bold"), bg="#a6e3a1", fg="#11111b", width=15, bd=0, pady=6, cursor="hand2", command=welcome_user)
start_btn.pack(pady=15)

# --- شاشة المساعد الرئيسية ---
main_frame = tk.Frame(root, bg="#1e1e2e")

tk.Label(main_frame, text="🎙️ HELIX ASSISTANT", font=("Arial", 16, "bold"), bg="#1e1e2e", fg="#89b4fa").pack(pady=10)

status_label = tk.Label(main_frame, text="الحالة: جاهز", font=("Arial", 10, "bold"), bg="#1e1e2e", fg="#a6e3a1")
status_label.pack()

# صندوق المحادثة
chat_box = scrolledtext.ScrolledText(main_frame, height=16, width=55, font=("Consolas", 10), bg="#313244", fg="white", bd=0, padx=10, pady=10, state=tk.DISABLED)
chat_box.pack(pady=12)

# ألوان الكلام جوه المحادثة
chat_box.tag_config("helix", foreground="#89b4fa", font=("Consolas", 10, "bold"))
chat_box.tag_config("user", foreground="#a6e3a1")
chat_box.tag_config("system", foreground="#f9e2af", font=("Consolas", 9, "italic"))

# زرار المايك الكبير
listen_btn = tk.Button(main_frame, text="🎤 اضغط واتكلم مع هيليكس", font=("Arial", 13, "bold"), bg="#89b4fa", fg="#11111b", width=28, bd=0, pady=10, cursor="hand2", command=start_listening)
listen_btn.pack(pady=10)

# أزرار اختصار سريعة
quick_frame = tk.Frame(main_frame, bg="#1e1e2e")
quick_frame.pack(pady=10)

tk.Button(quick_frame, text="Google", font=("Arial", 9, "bold"), bg="#45475a", fg="white", width=10, bd=0, pady=5, command=lambda: process_command("open google")).grid(row=0, column=0, padx=5)
tk.Button(quick_frame, text="YouTube", font=("Arial", 9, "bold"), bg="#45475a", fg="white", width=10, bd=0, pady=5, command=lambda: process_command("open youtube")).grid(row=0, column=1, padx=5)
tk.Button(quick_frame, text="My GitHub", font=("Arial", 9, "bold"), bg="#45475a", fg="white", width=10, bd=0, pady=5, command=lambda: process_command("open github account")).grid(row=0, column=2, padx=5)

root.mainloop()
