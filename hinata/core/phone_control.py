import json
import shutil
import subprocess


class PhoneControl:

    def run_command(self, command):
        if not shutil.which(command[0]):
            return None

        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode == 0:
                return result.stdout.strip()
        except (subprocess.TimeoutExpired, OSError):
            pass

        return None

    def get_battery(self):
        output = self.run_command(["termux-battery-status"])

        if not output:
            return None

        try:
            return json.loads(output)
        except json.JSONDecodeError:
            return None

    def get_phone_info(self):
        return {
            "android": self.run_command(
                ["getprop", "ro.build.version.release"]
            ),
            "sdk": self.run_command(
                ["getprop", "ro.build.version.sdk"]
            ),
            "model": self.run_command(
                ["getprop", "ro.product.model"]
            ),
            "ram": self.run_command(["free", "-h"]),
            "storage": self.run_command(["df", "-h", "/sdcard"]),
            "battery": self.get_battery()
        }

    def report(self):
        info = self.get_phone_info()

        print("\n===== HINATA PHONE HEALTH =====")
        print("Android:", info["android"] or "Unavailable")
        print("SDK:", info["sdk"] or "Unavailable")
        print("Model:", info["model"] or "Unavailable")

        print("\nRAM:")
        print(info["ram"] or "Unavailable")

        print("\nStorage:")
        print(info["storage"] or "Unavailable")

        print("\nBattery:")
        battery = info["battery"]

        if battery:
            print("Level:", battery.get("percentage", "Unknown"), "%")
            print("Status:", battery.get("status", "Unknown"))
            print("Health:", battery.get("health", "Unknown"))
            print("Temperature:", battery.get("temperature", "Unknown"), "°C")
        else:
            print("Battery information unavailable.")

        print("\nRead-only check complete.")
        return info

    def open_app(self, app_name):
        """Open an approved app or website using Android intents."""

        apps = {
            "youtube": "https://www.youtube.com",
            "instagram": "https://www.instagram.com",
            "whatsapp": "https://wa.me/",
            "email": "mailto:"
        }

        key = app_name.lower().strip()

        if key not in apps:
            return "Ye app supported list mein nahi hai."

        url = apps[key]

        try:
            result = subprocess.run(
                ["am", "start", "-a",
                 "android.intent.action.VIEW", "-d", url],
                capture_output=True,
                text=True,
                timeout=15
            )

            if result.returncode == 0:
                return key.capitalize() + " open karne ki request bhej di."
            return "App open nahi ho payi. Android ne request reject ki."

        except (subprocess.TimeoutExpired, OSError):
            return "App launch karte waqt error aaya."
