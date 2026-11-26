# Day 22 · Hallucination: Chaddha ki fake news

**Week 4 · Evals and safety** · [← Day 21](../day-21-p2-citations) · [Day 23 →](../day-23-eval-set) · [Roadmap](../day-01-roadmap)

> Chaddha sir: *"Rahul! WhatsApp pe aaya hai: kal se AI sab kaam karega, tumhari naukri gayi! 100% sach!"*

Rahul asks his Policy Bot about the Diwali bonus. The bot says *"2 mahine ki salary!"* (example). The sample policy has no bonus rule at all. The bot made it up, and said it with full confidence.

## The word: hallucination

**Hallucination** = a confident answer with no source behind it. Like a WhatsApp forward: poora confidence, source zero.

Why it happens: an LLM writes the most likely next words. "2 mahine ki salary" *sounds* like a normal bonus answer, so it comes out. Nothing in that step checks the facts, and the model does not know when it is wrong.

**Sahi lagna ≠ sahi hona.** Sounding right is not being right.

## Ilaaj 3: the three fixes

| # | Fix | Where you learnt it |
|---|---|---|
| 1 | Answer **only from the context** (the retrieved pages) | Day 16 |
| 2 | If the answer is not there, say **"Policy mein nahi likha"** | Day 16 rule, made clearer today |
| 3 | **Show the source** (file + page from metadata) | Day 21 |

## The code: make the rule clear

Your Day 16 prompt already had a "pata nahi" rule. Make it specific, so the bot has an exact sentence to fall back on:

```python
prompt = (
    "Sirf is context se jawab do. "
    "Na mile: Policy mein nahi likha.\n"
    f"{context}\nSawaal: {q}"
)
```

An exact fallback sentence is also easy to check in code later (Day 23 and 24).

## The trap: "jhooth mat bolna"

Many beginners add one line to the prompt, *"jhooth mat bolna"* or *"don't hallucinate"*, and think the job is done. It is not. The bot does not know which of its answers are wrong, so that line alone cannot stop it.

Write the rule, **then test it.**

## Jawab: bot ka jhooth pakka kaise pakdoge?

**Trick sawaal poocho**: a question whose answer is *not* in the policy. "Diwali bonus kitna milega?" is a good one, because the sample policy has no bonus rule.

| Bot answer | Verdict |
|---|---|
| "2 mahine ki salary!" | Hallucination ✗ |
| "Policy mein nahi likha." | Correct ✓ |

## Aaj ka kaam (about 40 minutes)

Standard library only. No API key needed for the files here.

1. **See both bots.** In this folder:
   ```
   python hallucination_demo.py
   ```
   `guess_bot` answers the Diwali bonus question confidently and wrongly. `rule_bot` says "Policy mein nahi likha." Try your own:
   ```
   python hallucination_demo.py "gym membership milti hai?"
   python hallucination_demo.py "WFH kitne din milte hain?"
   ```
   The demo also prints the exact prompt you would send to a real LLM.
2. **Update your real Policy Bot.** In your Day 20/21 project, change the prompt rule to the one above.
3. **Ask your bot 10 sawaal.** Use the 10 in [galat_jawab.csv](galat_jawab.csv) (7 normal, 3 trick) or write your own. Paste each bot answer in the `bot_jawab` column.
4. **Check each one against the policy.** Open the page, compare, write `sahi` or `galat`.
5. **Count:**
   ```
   python count_galat.py
   ```
   Find 3 galat jawab. If your bot gets everything right, add harder questions, especially ones the policy does not answer.
6. **Push to GitHub.** Commit with a message like `Day 22: clear 'not in policy' rule + 10 checked answers`.

Sirf sample ya public data. Never put real company documents in a public repo.

## Files in this folder

| File | What it is |
|---|---|
| [hallucination_demo.py](hallucination_demo.py) | A toy guessing bot vs a bot with the 3 fixes, on the same question; prints the prompt with today's rule |
| [galat_jawab.csv](galat_jawab.csv) | Homework sheet: 10 sawaal with the policy answer and page (3 are trick sawaal) |
| [count_galat.py](count_galat.py) | Counts your galat answers and checks the trick sawaal |
| [sample_docs/](sample_docs) | The same fictional Lala Infotech policies as Day 21 (sample data) |

`guess_bot` is a stand-in that imitates a confident guess so you can see the problem offline. A real LLM is not a lookup table, but it fails the same way: likely words, no fact check.

**3 galat mil gaye?** Comment **DONE** on the Day 22 reel. Tomorrow, Day 23: how do you put a number on how correct your bot is? You write the exam paper first: 20 asli sawaal.

*(Fictional story, real plan. Lala Infotech and its policies are made up for practice. The bot's wrong answer in the reel is an example.)*
