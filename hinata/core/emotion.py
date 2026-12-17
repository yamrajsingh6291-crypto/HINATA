import re


class EmotionDetector:

    def __init__(self):
        self.patterns = {
            "happy": [
                r"\bhaha+\b", r"\blol\b",
                r"\bawesome\b", r"\bgreat\b",
                r"\bkhush\b", r"\bmaza\b",
                r"\byay\b", r"😂", r"😁", r"🎉"
            ],

            "sweet": [
                r"\blove\b", r"\bpyar\b",
                r"\bpyaar\b", r"\bsweet\b",
                r"\bdear\b", r"❤️", r"🥰"
            ],

            "sad": [
                r"\bsad\b", r"\bdukh\b",
                r"\bdukhi\b", r"\budas\b",
                r"\budaas\b", r"\bro raha\b",
                r"\bro rahi\b", r"\bpareshan\b",
                r"\bmiss you\b", r"😢", r"😭"
            ],

            "serious": [
                r"\bimportant\b", r"\bserious\b",
                r"\bproblem\b", r"\bissue\b",
                r"\burgent\b", r"\bwarning\b"
            ],

            "calm": [
                r"\brelax\b", r"\bpeace\b",
                r"\bcalm\b", r"\bshanti\b",
                r"\bthik hai\b", r"\btheek hai\b"
            ]
        }

    def detect(self, message):

        text = str(message).lower()

        for emotion, patterns in self.patterns.items():
            for pattern in patterns:
                if re.search(pattern, text):
                    return emotion

        return "normal"
