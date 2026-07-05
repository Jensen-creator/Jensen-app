import json
import time
import speech_recognition as sr
from src.notifier import send_toast
from src.core.dispatcher import dispatch_command

def load_config():
    with open("config.json", "r") as f:
        return json.load(f)

def main():
    config = load_config()
    recognizer = sr.Recognizer()
    recognizer.energy_threshold = config["energy_threshold"]
    
    send_toast("Jensen Boot Daemon", "System initialized and monitoring...")
    
    while True:
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=config["phrase_time_limit"])
                
            text = recognizer.recognize_google(audio).lower()
            
            if config["wake_word"] in text:
                command = text.split(config["wake_word"])[-1].strip()
                if command:
                    dispatch_command(command)
                    
        except (sr.WaitTimeoutError, sr.UnknownValueError):
            continue
        except Exception as e:
            time.sleep(2)

if __name__ == "__main__":
    main()