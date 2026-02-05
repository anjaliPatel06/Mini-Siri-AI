import speech_recognition as sr
from groq import Groq
from dotenv import load_dotenv
import os
import win32com.client
import pythoncom

# =====================
# VOICE SETUP (WINDOWS – FEMALE, FAST, SIRI STYLE)
# =====================
speaker = win32com.client.Dispatch("SAPI.SpVoice")

voices = speaker.GetVoices()
speaker.Voice = voices.Item(1)    

speaker.Rate = 1                 
speaker.Volume = 100             

def speak(text):
    pythoncom.CoInitialize()
    speaker.Speak(text)

# =====================
# ENV & GROQ SETUP
# =====================
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# =====================
# SPEECH TO TEXT
# =====================
def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("\n Speak now (5 seconds)...")
        r.adjust_for_ambient_noise(source, duration=0.8)

        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except sr.WaitTimeoutError:
            print("No speech detected")
            return ""

    try:
        text = r.recognize_google(audio, language="en-IN")
        print("You:", text)
        return text

    except sr.UnknownValueError:
        print("Could not understand")
        return ""
    except sr.RequestError:
        print("Speech service error")
        return ""

# =====================
# LLM (FAST & SHORT ANSWERS)
# =====================
def ask_llm(question):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            temperature=0.3,     # focused + fast
            max_tokens=80,       # short replies
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a voice assistant like Siri. "
                        "Reply briefly and clearly. "
                        "Do not give long explanations."
                    )
                },
                {
                    "role": "user",
                    "content": question
                }
            ]
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        print("LLM Error:", e)
        return "Sorry, I had a problem answering that."

# =====================
# MAIN PROGRAM
# =====================
def main():
    print("✅ Mini Siri started")
    speak("Hello Anjali. I am your Mini Siri. You can ask me anything.")

    while True:
        user_text = listen()

        if not user_text.strip():
            continue

        if user_text.lower() in ["exit", "quit", "stop"]:
            speak("Goodbye Anjali. Have a nice day.")
            break

        answer = ask_llm(user_text)
        print("🤖 Siri:", answer)
        speak(answer)

# =====================
# START
# =====================
if __name__ == "__main__":
    main()
