# 🎙️ Helix Voice Assistant (v2.0.0) | المساعد الصوتي هيليكس

**Helix** is a sleek, lightweight, and beginner-friendly desktop voice assistant built with Python and `CustomTkinter`. Designed to be fast, clean, and easy to understand—now available as a standalone Windows app (`Helix.exe`) with **50+ built-in shortcuts** for developers and learners!  

**هيليكس (الإصدار 2.0)** هو مساعد صوتي شخصي خفيف وعصري مبني بلغة بايثون ومكتبة `CustomTkinter`. مصمم عشان يكون سريع وبسيط وسهل لأي حد يتعلم منه—ودلوقتي متاح كبرنامج ويندوز جاهز (`Helix.exe`) بيفتح أكتر من **50 موقع وأداة للمبرمجين** بصوتك!

---

## ✨ What's New in v2.0.0 | مميزات النسخة التانية

* 🎨 **Modern Dark-Mode GUI (`CustomTkinter`):** Sleek, rounded interface with live microphone status indicators and a dedicated Windows taskbar icon.
* 💾 **Smart Auto-Login (`Remember Me`):** Saves your profile locally (`helix_user.json`) on first sign-up so Helix welcomes you back immediately on future launches, with a **Log out / Reset Account** option.
* 🌐 **50+ Built-in Websites & Developer Shortcuts:** Clean dictionary-based routing to open your favorite tools hands-free:
  * **Developer & Coding Platforms:** GitHub, GitHub.dev, GitHub1s, GitLab, Stack Overflow, VS Code Web, Replit, Render, Netlify, Vercel, Hack Club, FreeCodeCamp, Codecademy, Coursera, PythonCompiler.io, Codextron, DarkCode, GitIngest, DeepWiki, and more.
  * **Google Workspace & AI:** Google, Gemini, Gmail, Drive, Classroom, Docs, Sheets, Slides, Forms, Meet, Maps, Translate, Calendar, News, Photos.
  * **Social & Search:** YouTube, LinkedIn, Reddit, Quora, X (Twitter), Facebook, Instagram, WhatsApp Web, Bing, DuckDuckGo, Yahoo.
* 🎙️ **Ambient Noise Filtering:** Automatically calibrates for background noise before listening for clearer voice recognition.
* 📝 **Bilingual Code Comments:** Fully documented in both English and Arabic so fellow learners can easily read, understand, and customize the code.

---

## 📥 Option 1: Download Windows App (No Python Needed!) | تحميل البرنامج جاهز

If you are on Windows and want to run **Helix** immediately without installing Python or libraries:
1. Go to the **[Releases Page](https://github.com)**.
2. Download **`Helix.exe`** under the latest release (**v2.0.0**).
3. Double-click to run *(if Windows SmartScreen shows a prompt because it's a new indie app, click **More info** → **Run anyway**)*.

---

## 🛠️ Option 2: Run from Source Code | التشغيل من الكود المصدري

Make sure you have **Python 3.x** installed, then install the required libraries:

```bash
pip install SpeechRecognition pyttsx3 pyaudio customtkinter
```

*(Note: If you face any issues installing `pyaudio` on Windows, try running `pip install pipwin` followed by `pipwin install pyaudio`).*

### ▶️ Running the Script
1. Clone the repository:
   ```bash
   git clone https://github.com
   ```
2. Navigate to the project folder:
   ```bash
   cd Helix-Voice-Assistant
   ```
3. Run the application:
   ```bash
   python Helix.py
   ```

---

## 🗣️ Example Voice Commands | أمثلة للأوامر الصوتية

Click **🎤 Speak Command** and try saying:
* `"What time is it?"` — Tells the current time out loud.
* `"Open GitHub account"` — Opens the creator's GitHub profile (`ahmed013python`).
* `"Open VS Code"` / `"Open Replit"` — Launches online coding editors.
* `"Open Hack Club"` / `"Open Codextron"` — Opens developer communities & learning hubs.
* `"Open Google Gemini"` / `"Open YouTube"` — Launches AI and media platforms.

---

## 💡 Inspiration & Credits | مصدر الإلهام

The initial speech recognition and text-to-speech concept was inspired by [this Python tutorial](https://youtube.com).  
From that seed, I engineered **Helix** into a full desktop application—adding a `CustomTkinter` GUI, persistent JSON user login, 50+ dictionary-routed commands, standalone `.exe` packaging, and complete bilingual documentation.

---

## 👨‍💻 Author | المطور

Created with ❤️ by **Ahmed Hossam** ([@ahmed013python](https://github.com)) — A 13-year-old Egyptian Python developer living in Abu Dhabi, passionate about Python, AI, and building clean, accessible tools.

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.
