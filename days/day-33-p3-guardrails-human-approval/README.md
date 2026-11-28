# Day 33 · P3 part 2: guardrails + insaan ki approval

**Week 5 · Agents + Project 3** · 

| | |
|---|---|
| What you learn | Human in the loop, limits |
| Aaj ka kaam | Ask for approval before confirming |
| Reel | Instagram and YouTube, 10 Dec 2026 |

## From the reel

"Tumhare agent ne 5 galat booking kar deen, bina pooche! Kal tak roko, warna bonus gaya."  Project 3, part 2.

Lala ki dukaan mein register munshi khud dekhta hai, par bada order Lala ke signature ke bina nahi jaata. Agent bhi waise:
Padhna, dhoondhna (get_slot): agent khud kare
Booking, cancel, payment: pehle insaan ki haan
Code mein 2 guard: slot sach mein khaali hai? Insaan ne "y" bola?

Jawab: final button tumhare haath. LLM sirf booking maangta hai, chalana ya rokna tumhara code aur tumhari haan decide karte hain.

Trap: "pehle poochna" sirf prompt mein likha, toh LLM use skip kar sakta hai. Guard code mein lagao.

Day 32 wale book_slot ko isse badlo (FUNCS se upar likho, warna FUNCS purana chalayega). get_slot aur SLOTS Day 32 wale sample:
```python
def book_slot(d, s, naam):
    if s not in get_slot(d):
        return "Khali nahi"
    if input("y/n ") != "y":
        return "Cancel"
    SLOTS[d].remove(s)
    return "Booked"
```

Aaj ka kaam: dono guard daalo aur ek aisi booking try karo jo tum nahi chahte, "n" dabao. Sirf sample data, fake naam. Comment mein likho GUARD.

Us dost ko bhejo jiska agent bina pooche kaam karta hai.

Kal Day 34: agent loop mein phas jaaye toh? Max steps, timeout aur logs. Follow karo.

(Fictional story, real plan. Voices and animation made with AI.)

Sirf sample ya public data. Never put real company documents or API keys in a public repo.

*(Lala Infotech and the characters are fictional. Voices and animation made with AI.)*

<!-- made by make_pack -->
