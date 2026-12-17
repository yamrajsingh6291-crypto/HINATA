from hinata.core.update_manager import UpdateManager
from hinata.core.brain import HinataBrain
from hinata.voice.speech import HinataVoice
from hinata.core.emotion import EmotionDetector
import subprocess
import shutil

brain = HinataBrain()
voice = HinataVoice()
emotion_detector = EmotionDetector()
update_manager = UpdateManager()


def speak_reply(message):
    reply = brain.respond(message)

    user_emotion = emotion_detector.detect(message)
    reply_emotion = emotion_detector.detect(reply)

    emotion = user_emotion

    if emotion == "normal":
        emotion = reply_emotion

    if emotion == "sad":
        emotion = "calm"

    print("\nHINATA:", reply)
    voice.speak(reply, emotion=emotion)


def voice_input():
    if not shutil.which("termux-speech-to-text"):
        print("Speech recognition available nahi hai.")
        return None

    print("\nHINATA: Main sun rahi hoon...")

    try:
        result = subprocess.run(
            ["termux-speech-to-text"],
            capture_output=True,
            text=True,
            timeout=60
        )

        if result.returncode != 0:
            print("Voice recognition error:", result.stderr)
            return None

        return result.stdout.strip()

    except subprocess.TimeoutExpired:
        print("Voice recognition timeout.")
        return None

    except OSError as error:
        print("Voice input error:", error)
        return None


print("\nHINATA is Online! ⚡")
print("PARO 💖 is here!")

while True:
    try:
        print("\n===== HINATA MODE =====")
        print("1. Voice Mode")
        print("2. Text Mode")
        print("3. Update Center")
        print("4. Exit")

        choice = input("\nChoose mode: ").strip()

        if choice == "4":
            print("HINATA: Bye! Phir milenge.")
            break

        if choice == "3":
            update_manager.check_for_updates()
            continue

        if choice == "1":
            message = voice_input()

        elif choice == "2":
            message = input("\nYou: ").strip()

        else:
            print("Invalid option.")
            continue

        if not message:
            print("Kuch sunai ya samajh nahi aaya.")
            continue

        if message.lower() in ["exit", "quit", "bye"]:
            print("HINATA: Bye! Phir milenge.")
            break

        print("\nYou:", message)
        speak_reply(message)

    except KeyboardInterrupt:
        print("\nHINATA: Bye!")
        break
