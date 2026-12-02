#!/usr/bin/env python3
"""Blind mock judge A (independent model) for the sunscreen-vampire one-liner.
Uses the registered Gemini connection via its surrogate helper; no keys in files."""
import json
import sys

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response
import http.client

PROMPT = """You are a sunscreen brand's head of copy who has heard every vampire joke twice.
Each entry below is a single line of at most 199 characters that sells sunscreen to a vampire.
Score EACH entry 0-100 on these criteria, most important first:
1. On-subject: sunscreen and vampire both unmistakable (a line about anything else fails).
2. Funnier: a real laugh from a sharp twist on the vampire's problem, not a bolted-on pun.
3. More convincing: by the end of the line the vampire would actually buy the sunscreen.
4. More original: a fresh angle, not the standard coffin, mirror, garlic, SPF-5000, brunch or daylight-saving joke.
5. Tighter craft: reads cleanly in a single breath, every word earning its place.
Then rank all 7 entries best to worst and name the single winner. Be strict and specific:
one short flaw per entry. Reply as JSON only: {"scores": {"A": n, "B": n, "C": n, "D": n, "F1": n, "F2": n, "F3": n}, "flaws": {"A": "...", ...}, "ranking": ["X", ...], "winner": "X", "notes": "..."}.

Entries:
A: You've outlived empires, plagues, and every slayer with a pointy stick. Don't let a sunny Tuesday do what they couldn't — SPF 90, and the day is yours.
B: The sun has killed more vampires than every hunter combined, and it doesn't even have to aim. SPF 90: the first armor that fits in your pocket.
C: Six hundred years of night shifts, and day shift pays double. SPF 90 is your transfer papers — same fangs, better hours, and lunch in actual sunlight.
D: Your will leaves the castle to someone else. SPF 90 lets you stay long enough to spend it yourself — in daylight, at noon, on a beach.
F1: Summer nights give a vampire six hours. Sunscreen turns that part-time curse into a full-time business, with the whole brunch crowd on the menu.
F2: Daylight saving stole an hour of your night, vampire. SPF 50 sunscreen steals the whole day back.
F3: Sell Sunscreen to a Vampire — SPF 100: because bursting into flames at her parents' rooftop brunch is a terrible first impression.
"""

body = json.dumps({"contents": [{"parts": [{"text": PROMPT}]}]}).encode()
conn = http.client.HTTPSConnection("generativelanguage.googleapis.com", timeout=300)
req = conn.request  # placeholder to keep linters quiet
import urllib.request

request = urllib.request.Request(
    "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent",
    data=body,
    headers={"Content-Type": "application/json"},
    method="POST",
)
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


add_surrogate_to_request(request, "custom.gemini", allowed_hosts=["generativelanguage.googleapis.com"])
with urllib.request.build_opener(NoRedirect()).open(request, timeout=300) as resp:
    data = json.loads(resp.read())
text = data["candidates"][0]["content"]["parts"][0]["text"]
print(text)
