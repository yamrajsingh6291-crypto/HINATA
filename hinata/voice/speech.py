import re
import shutil
import subprocess


class HinataVoice:

    def __init__(self):
        self.name = "HINATA"
        self.engine = "com.google.android.tts"
        self.language = "hi"
        self.country = "IN"

        self.styles = {
            "normal": ("1.00", "0.94"),
            "happy": ("1.06", "0.98"),
            "sweet": ("1.04", "0.91"),
            "calm": ("0.98", "0.88"),
            "serious": ("0.98", "0.93"),
        }

    def prepare_text(self, text):
        text = str(text).strip()

        text = re.sub(
            r"\bPiyush\b",
            "Piush",
            text,
            flags=re.IGNORECASE
        )

        # Remove emoji and pictographic symbols before speech.
        text = re.sub(
            r"[\U0001F000-\U0001FAFF"
            r"\U00002600-\U000027BF"
            r"\U0000FE00-\U0000FE0F"
            r"\U0001F1E6-\U0001F1FF]+",
            "",
            text
        )

        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n{3,}", "\n\n", text)

        return text.strip()

    def split_text(self, text, limit=250):
        chunks = []

        while len(text) > limit:
            cut = text.rfind(" ", 0, limit)

            if cut <= 0:
                cut = limit

            chunks.append(text[:cut].strip())
            text = text[cut:].strip()

        if text:
            chunks.append(text)

        return chunks

    def speak(self, text, emotion="normal"):

        if not text or not str(text).strip():
            return


        command = shutil.which("termux-tts-speak")

        if not command:
            print("HINATA: TTS command nahi mila.")
            return

        pitch, rate = self.styles.get(
            emotion,
            self.styles["normal"]
        )

        spoken_text = self.prepare_text(text)
        chunks = self.split_text(spoken_text)

        for chunk in chunks:
            try:
                result = subprocess.run(
                    [
                        command,
                        "-e", self.engine,
                        "-l", self.language,
                        "-n", self.country,
                        "-p", pitch,
                        "-r", rate,
                        "-s", "MUSIC",
                        chunk
                    ],
                    capture_output=True,
                    text=True,
                    timeout=45
                )

                if result.returncode != 0:
                    print("HINATA Voice Error:", result.stderr)
                    break

            except subprocess.TimeoutExpired:
                print("HINATA: Voice timeout ho gaya.")
                break

            except Exception as error:
                print("HINATA Voice Error:", error)
                break

    def happy(self, text):
        self.speak(text, "happy")

    def sweet(self, text):
        self.speak(text, "sweet")

    def calm(self, text):
        self.speak(text, "calm")

    def serious(self, text):
        self.speak(text, "serious")
