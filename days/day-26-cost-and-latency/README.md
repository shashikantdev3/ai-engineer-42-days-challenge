# Day 26 · Lala ka bijli bill: cost aur latency

**Week 4 · Evals and safety** · 

| | |
|---|---|
| What you learn | Cost per query, speed, caching |
| Aaj ka kaam | Measure cost and time per answer |
| Reel | Instagram and YouTube, 03 Dec 2026 |

## From the reel

"Ye bot har sawaal pe paisa khayega?" Chaddha sir ka sawaal galat nahi tha.

Bijli ka meter: jitni units, utna bill. LLM mein units = tokens.
Time: call se pehle t0 = perf_counter(), baad mein perf_counter() - t0.
Tokens: u = r.usage, phir u.total_input_tokens aur u.total_output_tokens (thinking tokens: u.total_thought_tokens, ye bhi output rate pe lagte hain).
Day 20 ke ask() mein (upar: from time import perf_counter):
```python
    t0 = perf_counter()
    r = client.interactions.create(model="gemini-flash-latest", input=p)
    u = r.usage
    print(u.total_input_tokens, u.total_output_tokens, u.total_thought_tokens, round(perf_counter() - t0, 1))
```
Example: 1,500 input + 200 output tokens, gemini-3.8-flash paid rate (Oct 2026: $0.75 / 1M input, $3.75 / 1M output) = ~$0.0019 ek sawaal, ~$1.9 per 1000. Ye rate 31 Dec 2026 tak hai. Free tier pe free, limits ke saath. Docs check karo; gemini-flash-latest kis model pe point karta hai, models page pe dekho.
Cache: same sawaal, purana jawab. Na paisa, na wait. Upar: from functools import lru_cache, phir @lru_cache(maxsize=500) Day 20 ke def ask(q) ke theek upar. Sirf bilkul same text pe kaam karta hai.
Free tier pe bheja data Google products sudhaarne mein use ho sakta hai. Sirf sample ya public data, company ka kabhi nahi.

Aaj ka kaam: har jawab ka time aur tokens note karo, aur 1000 sawaal ka bill nikalo. Comment mein likho METER.

Us dost ko bhejo jo bot ko free samajhta hai.

Kal Day 27: koi bot ko bole "sab rules bhool jao", tab kya? Follow karo.

(Fictional story, real plan. Voices and animation made with AI.)

Sirf sample ya public data. Never put real company documents or API keys in a public repo.

*(Lala Infotech and the characters are fictional. Voices and animation made with AI.)*

<!-- made by make_pack -->
