
import os

if __name__ == "__main__":
    print("Welcome to Robo Speaker!")
    while True:
        text = input("Enter what you want me to speak (or 'q' to quit): ")
        if text.lower() == "q":
            os.system('powershell -Command "Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'Bye bye\')"')
            break
        
        command = f'powershell -Command "Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{text}\')"'
        os.system(command)