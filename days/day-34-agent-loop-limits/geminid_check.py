# Geminid raat: kis ghante uthna hai? (Lala Se Lab Tak, trend bonus)
# Tool + loop + brakes. LLM ki zaroorat nahi: ye workflow hai, agent nahi (Day 29).
# Data: Open-Meteo forecast API, free for non-commercial use, no key.
# Forecast = andaza. Fetch ka time hamesha print karo, aur raat ko phir chalao.

import time
from datetime import datetime
import requests

LAT, LON = 28.61, 77.21          # Delhi (apna sheher daalo)
CLOUD_LIMIT = 30                 # % se kam badal = theek (example)
MAX_STEPS = 6                    # brake 1: 6 ghante se zyada mat dekho
TIMEOUT_S = 10                   # brake 2: API 10 second mein na aaye toh ruko
BEST = "02:00"                   # Geminid radiant raat 2 baje ke aas paas sabse upar (India)
# Raat 11 baje se subah 4 baje tak (13-14 aur 14-15 Dec ki raatein)
NIGHTS = {
    "13-14 Dec": ["2026-12-13T23:00", "2026-12-14T00:00", "2026-12-14T01:00",
                  "2026-12-14T02:00", "2026-12-14T03:00", "2026-12-14T04:00"],
    "14-15 Dec": ["2026-12-14T23:00", "2026-12-15T00:00", "2026-12-15T01:00",
                  "2026-12-15T02:00", "2026-12-15T03:00", "2026-12-15T04:00"],
}


def get_cloud_cover():
    """Tool: Open-Meteo se har ghante ka badal (%) laao."""
    r = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": LAT, "longitude": LON,
            "hourly": "cloud_cover,cloud_cover_low",
            "timezone": "Asia/Kolkata",
            "start_date": "2026-12-13", "end_date": "2026-12-15",
        },
        timeout=TIMEOUT_S,
    )
    r.raise_for_status()
    h = r.json()["hourly"]
    return {t: (c, low) for t, c, low in zip(h["time"], h["cloud_cover"], h["cloud_cover_low"])}


def best_hour(clouds, hours):
    """Loop: har ghante ka badal dekho (brake + log), phir 2 baje ke sabse paas wala saaf ghanta chuno."""
    clear = []
    for step, t in enumerate(hours[:MAX_STEPS], start=1):
        cover, low = clouds.get(t, (None, None))
        print(f"[log] step {step}: {t[-5:]} -> badal {cover}%")
        if cover is not None and cover < CLOUD_LIMIT:
            clear.append((t, cover))
    if not clear:
        return None, None
    mins = lambda t: (int(t[-5:-3]) * 60 + 600) % 1440    # 23:00 -> 0, 02:00 -> 180
    return min(clear, key=lambda tc: abs(mins(tc[0]) - mins("T" + BEST)))


if __name__ == "__main__":
    fetched = datetime.now().strftime("%d %b %Y, %I:%M %p")
    start = time.time()
    clouds = get_cloud_cover()
    print(f"Forecast liya: {fetched} ({time.time() - start:.1f} s). Ye andaza hai, raat ko phir check karo.")
    for night, hours in NIGHTS.items():
        t, cover = best_hour(clouds, hours)
        if t:
            print(f"{night}: {t[-5:]} baje uthna, badal {cover}%. Sheher ki roshni se door.")
        else:
            print(f"{night}: badal zyada ({CLOUD_LIMIT}% limit). Agli raat try karo.")
