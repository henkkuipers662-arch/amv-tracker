import os
import json
import hashlib
import requests
from pathlib import Path
from bs4 import BeautifulSoup

WEBHOOK = os.getenv("DISCORD_WEBHOOK_URL")
STATE = Path("state.json")


def load_users():
    with open("users.txt", encoding="utf-8") as f:
        return [x.strip() for x in f if x.strip() and not x.startswith("#")]


def notify(message):
    if not WEBHOOK:
        raise RuntimeError("Discord webhook ontbreekt")

    r = requests.post(
        WEBHOOK,
        json={"content": message[:1900]},
        timeout=20
    )
    r.raise_for_status()


def main():
    old = json.loads(STATE.read_text()) if STATE.exists() else {}
    new = dict(old)

    for user in load_users():
        user_id = user.rstrip("/").split("/")[-1]
        url = f"https://amvgg.com/profile/{user_id}"

        response = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=25
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        content = " ".join(soup.get_text(" ").split())
        if not content:
            print(f"Geen profieltekst gevonden: {user_id}")
            continue

        fingerprint = hashlib.sha256(
            content.encode("utf-8")
        ).hexdigest()

        if user_id not in old:
            print(f"Eerste controle: {user_id}")
        elif old[user_id] != fingerprint:
            notify(
                f"AMVGG profiel gewijzigd!\n"
                f"Gebruiker: {user_id}\n{url}"
            )

        new[user_id] = fingerprint
        print(f"Gecontroleerd: {user_id}")

    STATE.write_text(json.dumps(new, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()