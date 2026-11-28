# Day 24 · P2 ka score nikalo

**Week 4 · Evals and safety** · 

| | |
|---|---|
| What you learn | Scoring P2, fixing failures |
| Aaj ka kaam | Record your real score |
| Reel | Instagram and YouTube, 01 Dec 2026 |

## From the reel

Boss bole "20 mein se kitne?" aur tum har sawaal haath se check kar rahe ho? Chhutti khatre mein.

```python
Evals = bot ka report card: kitne sahi, aur laal nishaan jahan fail.
```
Ek loop: har sawaal bot se poocho, sahi jawab mila to score + 1.
Trap: ye simple check sirf shabd dhoondhta hai. 5 jawab khud bhi padho.
Galat jawabon ki list batati hai ki pehle kya theek karna hai. Number ke bina sirf andaaza.

```python
from bot import ask   # Day 20 ka bot
score = 0
for q, a in evals:    # Day 23 ki list
    if a.lower() in ask(q).lower():
        score += 1
    else:
        print("GALAT:", q)
print(f"Score: {score}/{len(evals)}")
```

(Video ka 14/20 sirf example hai. Tumhara asli score alag hoga. Sirf sample ya public data, company ka kabhi nahi.)

Aaj ka kaam: eval loop chalao, apna ASLI score likho, aur galat jawabon ki list banao. Comment mein likho SCORE.

Us dost ko bhejo jiska bot "perfect" hai.

Kal Day 25: 6 galat jawab, score kaise badhe? Follow karo.

(Fictional story, real plan. Voices and animation made with AI.)

Sirf sample ya public data. Never put real company documents or API keys in a public repo.

*(Lala Infotech and the characters are fictional. Voices and animation made with AI.)*

<!-- made by make_pack -->
