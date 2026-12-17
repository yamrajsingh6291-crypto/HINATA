import json
import re
from pathlib import Path


class FactMemory:

    def __init__(self):
        self.path = Path("data/facts.json")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.facts = self.load()

    def load(self):
        try:
            if self.path.exists():
                data = json.loads(self.path.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    return data
        except (OSError, json.JSONDecodeError):
            pass
        return {}

    def save(self):
        temp = self.path.with_suffix(".tmp")
        temp.write_text(
            json.dumps(self.facts, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )
        temp.replace(self.path)

    def clean_value(self, value):
        value = value.strip().rstrip(".!?")
        value = re.sub(r"\s+hai$", "", value, flags=re.I)
        return value.strip()

    def remember(self, message):
        text = message.strip().lower().rstrip(".!? ")

        patterns = [
            (r"(?:mera )?(?:favourite|favorite|fav) (?:colour|color) (?:hai )?(.+)", "favourite colour"),
            (r"(?:mera )?(?:favourite|favorite|fav) game (?:hai )?(.+)", "favourite game"),
            (r"(?:mera )?(?:favourite|favorite|fav) anime (?:hai )?(.+)", "favourite anime"),
            (r"mera favourite subject (?:hai )?(.+)", "favourite subject"),
            (r"mera favourite food (?:hai )?(.+)", "favourite food"),
            (r"mera naam (?:hai )?(.+)", "user name"),
            (r"my name is (.+)", "user name"),
            (r"mujhe (.+?) pasand nahi hai", "dislikes"),
            (r"mujhe (.+?) pasand hai", "likes"),
            (r"i like (.+)", "likes"),
            (r"i dislike (.+)", "dislikes"),
        ]

        for pattern, key in patterns:
            match = re.fullmatch(pattern, text, re.I)

            if match:
                value = self.clean_value(match.group(1))

                if value and len(value) <= 80:
                    old_value = self.facts.get(key)
                    self.facts[key] = value
                    self.save()

                    if old_value and old_value != value:
                        return f"Update kar liya! Ab mujhe yaad hai ki tumhara {key} {value} hai. 😊"

                    return f"Achha! Main yaad rakhungi ki tumhara {key} {value} hai. 😊"

        return None

    def recall(self, message):
        text = message.lower()

        questions = {
            "favourite colour": [
                "favourite colour", "favorite color",
                "fav colour", "fav color", "mera colour kya",
                "mera color kya", "colour kya", "color kya"
            ],
            "favourite game": [
                "favourite game", "favorite game",
                "fav game", "mera game kya"
            ],
            "favourite anime": [
                "favourite anime", "favorite anime",
                "fav anime", "mera anime kya"
            ],
            "favourite subject": [
                "favourite subject", "favorite subject"
            ],
            "favourite food": [
                "favourite food", "favorite food"
            ],
            "user name": [
                "mera naam kya", "my name"
            ],
            "likes": [
                "mujhe kya pasand", "what do i like"
            ],
            "dislikes": [
                "mujhe kya pasand nahi", "what do i dislike"
            ],
        }

        for key, phrases in questions.items():
            if key in self.facts and any(
                phrase in text for phrase in phrases
            ):
                value = self.facts[key]

                if key == "likes":
                    return f"Tumhe {value} pasand hai. 😊"

                if key == "dislikes":
                    return f"Tumhe {value} pasand nahi hai."

                if key == "user name":
                    return f"Tumhara naam {value} hai. 😊"

                return f"Tumhara {key} {value} hai. 😊"

        return None
