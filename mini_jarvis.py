from jarvis_voice import speak, listen
from jarvis_advice import check_advice
import schedule
import time
import os
import webbrowser
import shutil
import subprocess
import winshell  # for Recycle Bin

def handle_custom_commands(command):
    if 'open' in command:
        if 'chrome' in command:
            speak("Opening Chrome")
            os.system("opening chrome ")
        elif 'notepad' in command:
            speak("Opening Notepad")
            os.system("start notepad")
        elif 'calculator' in command:
            speak("Opening Calculator")
            os.system("start calc")
        elif 'kamla' in command:
            speak("Opening Kamla")
            os.startfile(r"C:\Games\KAMLA")
        elif 'valorant' in command:
            speak("Launching Valorant, good luck!")
            os.startfile("C:\\Path\\To\\Your\\ValorantShortcut.lnk")
        else:
            speak("App not recognized.")

    elif 'search google for' in command:
        query = command.replace("search google for", "")
        speak(f"Searching Google for {query}")
        webbrowser.open(f"https://www.google.com/search?q={query}")

    elif 'search youtube for' in command:
        query = command.replace("search youtube for", "")
        speak(f"Searching YouTube for {query}")
        webbrowser.open(f"https://www.youtube.com/results?search_query={query}")

    else:
        speak("Sorry, I don't understand that yet.")

def monitor_task():
    tips = check_advice()
    if tips:
        for tip in tips:
            speak(tip)
    else:
        speak("All systems are running smoothly.")

# Schedule system check every 5 minutes
schedule.every(5).minutes.do(monitor_task)

speak("Hello, I am your Jarvis assistant.")

while True:
    print("Say 'status' to check system health or 'exit' to quit.")
    command = listen()

    if 'status' in command:
        monitor_task()
    elif 'exit' in command:
        speak("Goodbye!")
        break
    else:
        handle_custom_commands(command)

    schedule.run_pending()
    time.sleep(1)
def clean_junk():
    temp = os.environ['TEMP']
    windows_temp = r"C:\Windows\Temp"
    prefetch = r"C:\Windows\Prefetch"

    print("Cleaning temporary files...")
    for folder in [temp, windows_temp, prefetch]:
        try:
            for filename in os.listdir(folder):
                file_path = os.path.join(folder, filename)
                try:
                    if os.path.isfile(file_path) or os.path.islink(file_path):
                        os.unlink(file_path)
                    elif os.path.isdir(file_path):
                        shutil.rmtree(file_path, ignore_errors=True)
                except Exception as e:
                    print(f"Failed to delete {file_path}. Reason: {e}")
        except Exception as e:
            print(f"Could not access {folder}: {e}")

    print("Cleaning Recycle Bin...")
    try:
        winshell.recycle_bin().empty(confirm=False, show_progress=False, sound=False)
    except Exception as e:
        print(f"Failed to empty Recycle Bin: {e}")

    print("Cleanup complete.")