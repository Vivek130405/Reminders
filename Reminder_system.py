import time
import datetime
import os
import pyttsx3
import speech_recognition as sr


recognizer = sr.Recognizer()
mic = sr.Microphone()



def speak(text):
    """Speaks the given text out loud. Re-initializes every time to prevent Windows loop freezes."""
    print(f"Assistant: {text}")
    
 
    engine = pyttsx3.init()
    engine.setProperty('rate', 130) 
    engine.setProperty('volume', 1.0)
    
  
    voices = engine.getProperty('voices')
    if len(voices) > 1:
        engine.setProperty('voice', voices[1].id)
        
    engine.say(text)
    engine.runAndWait() 
    
   
    del engine 

def load_reminders(filepath="reminders.txt"):
    """Reads reminders from the text file."""
    reminders = []
    if not os.path.exists(filepath):
        print(f"Error: {filepath} not found. Please create it.")
        return reminders

    with open(filepath, 'r') as file:
        for line in file:
            line = line.strip()
            if not line or ',' not in line:
                continue 
            
            time_str, message = line.split(',', 1)
            reminders.append({"time": time_str.strip(), "message": message.strip()})
            
    return reminders

def listen_for_confirmation():
    """Listens to the microphone and returns the recognized text."""
    with mic as source:
        print("\n[Listening for confirmation...]")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            text = recognizer.recognize_google(audio).lower()
            print(f"Patient said: '{text}'")
            return text
            
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            print("[Warning: Speech recognition API unavailable]")
            return ""

def execute_reminder(reminder_msg):
    """Handles the looping reminder logic until the patient confirms."""
    confirmed = False
    
    prompt_text = f"Hello. It is time to {reminder_msg}. Please say YES, or DONE, when you are finished."
    
    while not confirmed:
      
        speak(prompt_text)
        
        
        response = listen_for_confirmation()
        
        
        valid_responses = ["yes", "done", "haan", "yeah", "ok", "okay"]
        
        if any(word in response for word in valid_responses):
            speak("Very good. Reminder completed.")
            confirmed = True
        else:
            print("[No valid confirmation. Waiting 4 seconds before repeating...]")
            time.sleep(4)



def main():
    print("=============================================")
    print("Alzheimer's Patient Reminder System Started")
    print("Press Ctrl+C to exit.")
    print("=============================================")
    
    reminders = load_reminders("reminders.txt")
    last_triggered = {}

    while True:
        now = datetime.datetime.now()
        current_time = now.strftime("%H:%M")
        current_date = now.strftime("%Y-%m-%d")

        for rem in reminders:
            if rem["time"] == current_time:
                if last_triggered.get(rem["time"]) != current_date:
                    
                    print(f"\n--- Triggering Reminder for {current_time} ---")
                    execute_reminder(rem["message"])
                    
                    last_triggered[rem["time"]] = current_date
                    reminders = load_reminders("reminders.txt")
        
        time.sleep(10)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nSystem shut down safely.")