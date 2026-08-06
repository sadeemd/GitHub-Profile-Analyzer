import json
from pathlib import Path

REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)


def save_json(profile):
    """Save GitHub profile as a JSON file."""
    username = profile["login"]
    file_path = REPORTS_DIR / f"{username}_profile.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(profile, file, indent=4)

    print(f"JSON report saved: {file_path}")


def save_txt(profile):
    """Save GitHub profile as a TXT file."""
    username = profile["login"]
    file_path = REPORTS_DIR / f"{username}_profile.txt"

    with open(file_path, "w", encoding="utf-8") as file:
        file.write("=== GitHub Profile ===\n\n")
        file.write(f"Username       : {profile['login']}\n")
        file.write(f"Name           : {profile['name']}\n")
        file.write(f"Public Repos   : {profile['public_repos']}\n")
        file.write(f"Followers      : {profile['followers']}\n")
        file.write(f"Following      : {profile['following']}\n")
        file.write(f"Account Created: {profile['created_at']}\n")

    print(f"TXT report saved: {file_path}")