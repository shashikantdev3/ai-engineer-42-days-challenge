# Day 34 · Agent loop mein phas na jaye

**Week 5 · Agents + Project 3** · 

| | |
|---|---|
| What you learn | Max steps, timeouts, logs |
| Aaj ka kaam | Add max steps and logging |
| Reel | Instagram and YouTube, 11 Dec 2026 |

## From the reel

"Tumhara agent 20 minute se get_slot hi chala raha hai! Kal demo hai, atka toh hike gaya."  Project 3, Day 34.

GPS jaisa: galat mod, recalculating, wahi chakkar. Agent bhi wahi tool baar baar maang sakta hai.

Agent ke 3 brake:
Max steps: range(5), 5 step ke baad bas
Timeout: 30 second ke baad break
Logs: har step mein kaunsa tool chala
(5 aur 30 sirf example hain; apne kaam ke hisaab se rakho.)

Trap: prompt mein "mat ghoomna" likhna kaafi nahi. Brake loop rokte hain, log batata hai kyun ghooma.
Jawab: log mein tha. Date "22 Nov" ja rahi thi, SLOTS mein "2026-11-22". Har baar khaali list, toh LLM phir maangta raha.
(Ye date wala bug ek example hai, samjhane ke liye.)

Support mein logs padhte ho? Wahi skill yahan kaam aati hai.

```python
Code (max steps + timeout + logging): GitHub Day 34 folder, link bio mein.
```

Aaj ka kaam: apne agent mein max steps, timeout aur logging daalo, phir log padho aur galti dhoondho. Sirf sample slots, fake naam. Comment mein likho LOOP.

Us dost ko bhejo jiska agent gol gol ghoomta hai.

Kal Day 35: project ban gaya, par 60 second mein dikhaoge kaise? Follow karo.

(Fictional story, real plan. Voices and animation made with AI.)

## Code

Code (agent_step = Day 32 ka loop, ek chakkar; msg = sample sawaal)
```python
import logging, time
logging.basicConfig(level=logging.INFO)
log = logging.getLogger("agent")
msg = "Kal 4 baje ka slot book karo"
start = time.time()
for step in range(5):
    if time.time() - start > 30:
        break
    r = agent_step(msg)
    if r is None:
        break
    log.info(f"{step}: {r}")
```

## Bonus: Geminid raat ka best ghanta (`geminid_check.py`)

Trend bonus reel (Geminid meteor shower, 13 and 14 Dec 2026). Same idea as today: a tool, a loop and brakes, but no LLM. The rule is clear (badal 30% se kam), so this is a workflow, not an agent (Day 29).

- Tool: one `requests.get` to the free Open-Meteo forecast API (`hourly=cloud_cover`, `timezone=Asia/Kolkata`, no key for non-commercial use).
- Loop: 11 PM to 4 AM, one `[log]` line per hour.
- Brakes: `timeout=10` and `MAX_STEPS = 6`.
- Output: the clear hour closest to 2 AM, when the Geminid radiant is highest in India.

Run it: `pip install requests`, change `LAT, LON` to your city, then `python geminid_check.py`. A forecast is an estimate: run it again on the night. 30% and 6 steps are example values.

Aaj ka kaam: apne sheher ka best ghanta comment mein likho (TAARE).

Sirf sample ya public data. Never put real company documents or API keys in a public repo.

*(Lala Infotech and the characters are fictional. Voices and animation made with AI.)*

<!-- made by make_pack -->
