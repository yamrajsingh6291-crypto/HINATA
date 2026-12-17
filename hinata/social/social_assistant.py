import re


class SocialAssistant:

    IMPORTANT_KEYWORDS = [
        "love", "relationship", "breakup", "sorry",
        "angry", "upset", "promise", "money",
        "payment", "password", "personal", "trust",
        "family", "emergency", "important",
        "प्यार", "रिश्ता", "माफ", "गुस्सा",
        "पैसे", "परिवार", "जरूरी", "महत्वपूर्ण",
        "नाराज", "नाराज़", "परेशान", "दुखी",
        "गलतफहमी", "भरोसा", "वादा", "आपातकाल"
    ]

    def analyze(self, message, conversation=""):
        message = str(message).strip()
        conversation = str(conversation).strip()

        if not message:
            return {
                "analysis": "Empty message",
                "suggestions": [],
                "approval_required": False,
                "send_automatically": False
            }

        text = (conversation + " " + message).lower()
        important = any(word in text for word in self.IMPORTANT_KEYWORDS)

        if re.search(r"\b(hi|hello|hey|hii)\b", message.lower()):
            suggestions = [
                "Hey! Kaise ho? 😊",
                "Hello! Kya chal raha hai?",
                "Hi! Bahut din baad."
            ]
        elif any(word in text for word in ["thank", "thanks", "शुक्रिया"]):
            suggestions = [
                "You're welcome! 😊",
                "Koi baat nahi!",
                "Mention not!"
            ]
        elif important:
            suggestions = [
                "Main tumhari baat samajhna chahta hoon.",
                "Thoda aur bataoge?",
                "Is par araam se baat karte hain."
            ]
        else:
            suggestions = [
                "Achha, phir kya hua?",
                "Samajh gaya. Thoda aur batao.",
                "Interesting! 😊"
            ]

        return {
            "analysis": "Important conversation" if important else "Normal conversation",
            "suggestions": suggestions,
            "approval_required": important,
            "send_automatically": False
        }
