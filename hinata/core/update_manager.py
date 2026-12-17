
import json
import os
import shutil
import tempfile
import zipfile

from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

from hinata.config.settings import Settings

OWNER = "yamrajsingh6291-crypto"
REPOSITORY = "HINATA"

API_URL = (
    f"https://api.github.com/repos/{OWNER}/{REPOSITORY}/releases/latest"
)

PROJECT_DIR = Path(__file__).resolve().parents[2]

PROTECTED = {
    ".env",
    "models",
    "data",
    "backups",
    "__pycache__",
    ".git",
}


class UpdateManager:

    @staticmethod
    def parse_version(version):
        parts = version.lstrip("v").split(".")

        if len(parts) != 3 or not all(part.isdigit() for part in parts):
            return None

        return tuple(int(part) for part in parts)

    def get_latest_release(self):
        request = Request(
            API_URL,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "HINATA-Update-Center",
            },
        )

        with urlopen(request, timeout=20) as response:
            return json.loads(response.read().decode("utf-8"))

    def check_for_updates(self):
        print("\n===== HINATA UPDATE CENTER =====")

        current = getattr(Settings, "VERSION", "0.1.0")

        try:
            release = self.get_latest_release()
        except HTTPError as error:
            print("GitHub error:", error.code)
            return
        except (URLError, TimeoutError, OSError, ValueError) as error:
            print("Internet/API error:", error)
            return

        if release.get("draft") or release.get("prerelease"):
            print("Koi stable release available nahi hai.")
            return

        latest = release.get("tag_name", "").lstrip("v")

        print("Current Version:", current)
        print("Latest Version:", latest)
        print("Release:", release.get("name") or latest)
        print("\n===== RELEASE NOTES =====")
        print(release.get("body") or "No release notes.")
        print("\nRelease URL:", release.get("html_url", ""))

        current_version = self.parse_version(current)
        latest_version = self.parse_version(latest)

        if current_version is None or latest_version is None:
            print("\nVersion format valid nahi hai.")
            return

        if latest_version == current_version:
            print("\nHINATA already latest version par hai.")
            return

        if latest_version < current_version:
            print("\nGitHub par older release available hai.")
            return

        print("\nNew update available!")

        choice = input(
            "Update ZIP download aur prepare karein? (y/n): "
        ).strip().lower()

        if choice != "y":
            print("Update cancelled.")
            return

        self.download_update(release)

    def download_update(self, release):
        assets = release.get("assets", [])

        zip_url = next(
            (
                asset.get("browser_download_url")
                for asset in assets
                if asset.get("name", "").endswith(".zip")
            ),
            None,
        )

        if not zip_url:
            print(
                "Release mein downloadable ZIP asset nahi mila."
            )
            print(
                "GitHub Source code ZIP ko automatic install nahi karenge."
            )
            return

        try:
            with tempfile.TemporaryDirectory() as temp_dir:
                zip_path = Path(temp_dir) / "update.zip"

                request = Request(
                    zip_url,
                    headers={
                        "User-Agent": "HINATA-Update-Center"
                    },
                )

                with urlopen(request, timeout=60) as response:
                    with open(zip_path, "wb") as file:
                        shutil.copyfileobj(response, file)

                with zipfile.ZipFile(zip_path, "r") as archive:
                    names = archive.namelist()

                    if not names:
                        raise ValueError("ZIP file empty hai.")

                    print("\nZIP download successful.")
                    print("Files found:", len(names))
                    print("Update abhi install nahi hua.")
                    print(
                        "Pehle release package verify karna zaroori hai."
                    )

        except (
            HTTPError,
            URLError,
            TimeoutError,
            OSError,
            zipfile.BadZipFile,
            ValueError,
        ) as error:
            print("Update download error:", error)
