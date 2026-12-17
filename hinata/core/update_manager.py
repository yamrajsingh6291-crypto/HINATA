import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

from hinata.config.settings import Settings


OWNER = "yamrajsingh6291-crypto"
REPOSITORY = "HINATA"

API_URL = (
    f"https://api.github.com/repos/{OWNER}/{REPOSITORY}/releases/latest"
)


class UpdateManager:

    def check_for_updates(self):
        request = Request(
            API_URL,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "HINATA-Update-Center"
            }
        )

        try:
            with urlopen(request, timeout=15) as response:
                release = json.loads(
                    response.read().decode("utf-8")
                )

        except HTTPError as error:
            if error.code == 404:
                print("Abhi koi GitHub release publish nahi hui.")
            else:
                print("GitHub error:", error.code)
            return

        except (URLError, TimeoutError, OSError, ValueError) as error:
            print("Internet ya API error:", error)
            return

        if release.get("draft") or release.get("prerelease"):
            print("Koi stable release available nahi hai.")
            return

        latest = release.get("tag_name", "")
        current = getattr(Settings, "VERSION", "0.1.0")

        print("\n===== HINATA UPDATE CENTER =====")
        print("Current Version:", current)
        print("Latest Version:", latest)
        print("Release:", release.get("name") or latest)

        print("\n===== RELEASE NOTES =====")
        print(release.get("body") or "No release notes.")

        print("\nRelease URL:", release.get("html_url", ""))

        if latest == current:
            print("\nHINATA version tag latest release ke barabar hai.")
        else:
            print("\nRelease version check complete.")
            print("Automatic installation abhi disabled hai.")
