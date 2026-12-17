import re


class LanguageEngine:

    WORDS = {
        "m": "main",
        "mai": "main",
        "me": "main",
        "thik": "theek",
        "thek": "theek",
        "mst": "mast",
        "tm": "tum",
        "tu": "tum",
        "hu": "hoon",
        "hn": "haan",
        "ha": "haan",
        "kr": "kar",
        "kro": "karo",
        "rhi": "rahi",
        "rha": "raha",
        "nhi": "nahi",
        "ni": "nahi",
        "ky": "kya",
        "q": "kyun",
        "thx": "thanks",
        "plz": "please",
        "plss": "please",
        "fr": "phir",
        "or": "aur",
        "acha": "achha",
        "accha": "achha",
        "kese": "kaise",
        "smjh": "samajh",
        "btao": "batao",
        "ku6": "kuch",
        "kch": "kuch",
        "kux": "kuch",
        "bs": "bas",
        "sti": "masti",
        "chl": "chal",
        "yr": "yaar",
        "yrr": "yaar",
        "hnji": "haan ji",
        "bt": "baat",
        "kya": "kya",
        "bta": "bata",
        "krna": "karna",
        "krni": "karni",
        "rha": "raha",
        "rahi": "rahi",
        "huu": "hoon",
        "h": "hai",
    }

    def normalize(self, message):
        text = str(message).strip().lower()
        text = re.sub(r"[^/\w\s😂😊❤️😭😢]", " ", text)

        for short, full in self.WORDS.items():
            text = re.sub(
                rf"(?<!\w){re.escape(short)}(?!\w)",
                full,
                text
            )

        text = re.sub(r"\s+", " ", text)
        return text.strip()

    def detect_intent(self, message):
        text = self.normalize(message)

        # Greeting
        if re.search(
            r"\b(hello|hi|hii|hey|namaste|good morning|good night)\b",
            text
        ):
            return "greeting"

        # Thanks
        if re.search(
            r"\b(thanks|thank you|shukriya|dhanyawad)\b",
            text
        ):
            return "thanks"

        # Casual chat: user is simply relaxing or sitting
        if re.search(
            r"\b(kuch nahi bas|bas kuch nahi|"
            r"kuch nahi main bas|"
            r"main bas baitha|main bas baithi|"
            r"bas baitha hoon|bas baithi hoon|"
            r"kuch nahi baitha hoon|"
            r"kuch nahi baithi hoon)\b",
            text
        ):
            return "casual_chat"

        # Casual conversation
        if re.search(
            r"\b(mast aur tum|aur tum|"
            r"main bhi mast|kya chal raha hai)\b",
            text
        ):
            return "casual_chat"

        # Activity question
        if re.search(
            r"\b(kya kar rahi ho|tum kya kar rahi ho|"
            r"kya kar rahe ho|tum kya kar rahe ho|"
            r"abhi kya kar rahi ho)\b",
            text
        ):
            return "activity_question"

        # Wellbeing
        if re.search(
            r"\b(kya haal hai|kaise ho|kaisi ho|"
            r"main theek hoon|main mast hoon|"
            r"main badhiya hoon|sab badhiya)\b",
            text
        ):
            return "wellbeing"

        # Sad / low mood
        if re.search(
            r"\b(udas hoon|dukhi hoon|mann nahi hai|"
            r"achha nahi lag raha|bahut bura lag raha)\b",
            text
        ):
            return "sad"

        # Help request
        if re.search(
            r"\b(help|madad|problem|pareshani|samajh nahi aa raha)\b",
            text
        ):
            return "help"

        return "general"
