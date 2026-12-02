# Note: This script was created by someone from Germany, which is why many outputs and texts are in German.

import os
import datetime
from zoneinfo import ZoneInfo
import requests

COOKIE = os.environ["ROBLOX_COOKIE"]
URL = "https://roblox.com"

de_time = ZoneInfo("Europe/Berlin")
now = datetime.datetime.now(de_time)
year = now.year

# Target dates
december_start = datetime.datetime(year, 12, 1, 0, 0, 0, tzinfo=de_time)
christmas_24 = datetime.datetime(year, 12, 24, 0, 0, 0, tzinfo=de_time)
christmas_25 = datetime.datetime(year, 12, 25, 0, 0, 0, tzinfo=de_time)
christmas_26 = datetime.datetime(year, 12, 26, 0, 0, 0, tzinfo=de_time)
christmas_end = datetime.datetime(year, 12, 27, 0, 0, 0, tzinfo=de_time)
new_years_eve = datetime.datetime(year, 12, 31, 0, 0, 0, tzinfo=de_time)

if now < december_start:
    # Phase 1: Before December (Jan - Nov) -> Days and months until Dec 1
    diff = december_start - now
    days = int(diff.total_seconds() // 86400)
    months = (12 - now.month) - (1 if now.day > 1 else 0)
    if months < 0:
        months = 0
    new_text = (
        f"Countdown bis Dezember: {days} Tage\n"
        f"Das sind noch {months} Monate!"
    )

elif now < christmas_24:
    # Phase 2: In December (Dec 1 - Dec 23) -> Hours until next day & days until Christmas
    next_day = (now + datetime.timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
    hours_tomorrow = int((next_day - now).total_seconds() // 3600)
    days_christmas = int((christmas_24 - now).total_seconds() // 86400)
    new_text = (
        f"Noch {hours_tomorrow} Stunden bis zum nächsten Tag\n"
        f"Das sind noch {days_christmas} Tage bis Weihnachten!"
    )

elif now < christmas_25:
    # Dec 24
    new_text = "Frohe Weihnachten! 🎄"

elif now < christmas_26:
    # Dec 25
    new_text = "Viel Spaß beim Geschenke auspacken 🎁"

elif now < christmas_end:
    # Dec 26
    new_text = "Frohe Weihnachten! 🎄"

elif now < new_years_eve:
    # Dec 27 - Dec 30 (Regular days without holiday)
    new_text = "Aktuell nichts Besonderes ✨"

else:
    # Dec 31 (New Year's Eve)
    new_text = "🎆"

# Send request to Roblox API
session = requests.Session()
session.cookies[".ROBLOSECURITY"] = COOKIE

response = session.post(URL, json={"description": new_text})
if response.status_code == 403 and "x-csrf-token" in response.headers:
    session.headers["x-csrf-token"] = response.headers["x-csrf-token"]
    response = session.post(URL, json={"description": new_text})

print("Updated bio text:\n" + new_text)
print("HTTP Status:", response.status_code, response.text)
