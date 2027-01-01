#!/usr/bin/env python3
"""Record any line in sentences.json or conversations.json that has no clip yet: python3 record.py

Uses the older Standard-A voice at slow speed: the newer Chirp voices add a vowel to 唔 and 五. Conversations use
Standard-B for the second person. The key comes from GOOGLE_TTS_KEY, .env here,
or the .env of the language-learning project next door.
"""
import base64, json, os, sys, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VOICE, RATE = "yue-HK-Standard-", 0.75


def get_key():
    if os.environ.get("GOOGLE_TTS_KEY"):
        return os.environ["GOOGLE_TTS_KEY"]
    for env in (ROOT / ".env", ROOT.parent / "language-learning" / ".env"):
        if env.exists():
            for line in env.read_text().splitlines():
                if line.startswith("GOOGLE_TTS_KEY="):
                    return line.split("=", 1)[1].strip()
    sys.exit("No Google key found.")


def record(s, key):
    out = ROOT / "audio" / f"{s['id']}.mp3"
    body = {"input": {"text": s["text"]}, "voice": {"languageCode": "yue-HK", "name": VOICE + s.get("voice", "A")},
            "audioConfig": {"audioEncoding": "MP3", "speakingRate": RATE}}
    req = urllib.request.Request("https://texttospeech.googleapis.com/v1/text:synthesize", json.dumps(body).encode(),
                                 {"Content-Type": "application/json", "x-goog-api-key": key})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            out.write_bytes(base64.b64decode(json.load(r)["audioContent"]))
    except urllib.error.HTTPError as e:
        return f"{s['id']}: Google refused the request ({e.code})"
    return f"{s['id']}: recorded"


def main():
    (ROOT / "audio").mkdir(exist_ok=True)
    lines = [s for name in ("sentences.json", "conversations.json") for s in json.loads((ROOT / name).read_text(encoding="utf-8"))]
    todo = [s for s in lines if not (ROOT / "audio" / f"{s['id']}.mp3").exists()]
    if todo:
        key = get_key()
        with ThreadPoolExecutor(4) as pool:
            print("\n".join(pool.map(lambda s: record(s, key), todo)))


if __name__ == "__main__":
    main()
