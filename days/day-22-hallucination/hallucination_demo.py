"""Day 22: hallucination, and the 3 fixes.

Standard library only. Run:
    python hallucination_demo.py
    python hallucination_demo.py "gym membership milti hai?"

Two toy bots answer the same question:
  guess_bot  imitates an LLM with no rules: it always says something that SOUNDS right.
  rule_bot   answers only from the policy pages, says "Policy mein nahi likha." when
             nothing matches, and prints the source (file + page) from metadata.

Both are stand-ins so you can see the idea offline. A real LLM is not a lookup table,
but it does the same thing as guess_bot: it writes likely next words, and nothing in
that step checks the facts.
"""

import re
import sys
from pathlib import Path

DOCS = Path(__file__).parent / "sample_docs"
PAGE_MARK = re.compile(r"^--- page (\d+) ---$", re.MULTILINE)
NOT_IN_POLICY = "Policy mein nahi likha."

STOP = {"a", "an", "the", "is", "are", "to", "of", "in", "and", "or", "for", "can",
        "hai", "hain", "ka", "ki", "ke", "ko", "kya", "se", "me", "mein", "kitna",
        "kitne", "kitni", "milta", "milti", "milte", "milega", "jaye", "karna", "karein"}
SYNONYMS = {"din": "days", "chutti": "leave", "kho": "lost", "ghar": "home"}

# What a confident guesser says. Each answer sounds right. None of them is checked.
GUESSES = {
    "bonus": "Har employee ko 2 mahine ki salary milegi!",
    "gym": "Haan, sabko free gym membership milti hai!",
    "wfh": "WFH 3 din per week milta hai!",
    "leave": "Saal mein 24 paid leave milti hain!",
}


def words(text):
    out = []
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        w = SYNONYMS.get(w, w)
        if w not in STOP:
            out.append(w)
    return out


def load_chunks():
    """One chunk per page, with metadata {file, page} (same as Day 21)."""
    chunks = []
    for path in sorted(DOCS.glob("*.txt")):
        parts = PAGE_MARK.split(path.read_text(encoding="utf-8"))
        for i in range(1, len(parts), 2):
            body = parts[i + 1].strip()
            if body:
                chunks.append({"text": body, "meta": {"file": path.stem, "page": int(parts[i])}})
    return chunks


def search(chunks, q, n_results=3, min_score=1):
    q_words = set(words(q))
    scored = []
    for c in chunks:
        score = sum(1 for w in set(words(c["text"])) if w in q_words)
        if score >= min_score:
            scored.append((score, c))
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [c for _, c in scored[:n_results]]


def guess_bot(q):
    """No context, no rule: always a confident answer."""
    for key, answer in GUESSES.items():
        if key in q.lower():
            return answer
    return "Haan bilkul, policy mein ye allowed hai!"


def build_prompt(q, context):
    """The Day 16 prompt with today's clearer rule. This is what you send to the real LLM."""
    return (
        "Sirf is context se jawab do. "
        f"Na mile: {NOT_IN_POLICY}\n"
        f"{context}\nSawaal: {q}"
    )


def rule_bot(chunks, q):
    """Fix 1: only the context. Fix 2: 'Policy mein nahi likha'. Fix 3: source from metadata."""
    top = search(chunks, q)
    if not top:
        return NOT_IN_POLICY, []
    q_words = set(words(q))
    sentences = re.split(r"(?<=[.!?])\s+", top[0]["text"])
    best = max(sentences, key=lambda s: sum(1 for w in words(s) if w in q_words))
    return best, [c["meta"] for c in top]


def main():
    q = " ".join(sys.argv[1:]) or "Diwali bonus kitna milega?"
    chunks = load_chunks()

    print("Sawaal:", q)
    print()
    print("guess_bot (no rules):  ", guess_bot(q))
    print("   -> sounds right. Source: none. Nothing was checked against the policy.")
    print()
    answer, src = rule_bot(chunks, q)
    print("rule_bot (3 fixes):    ", answer)
    if src:
        print("   source:", ", ".join(f"{s['file']} page {s['page']}" for s in src))
    else:
        print("   source: none, so the bot said it is not in the policy")
    print()
    top = search(chunks, q)
    context = "\n\n".join(c["text"] for c in top) if top else "(koi page nahi mila)"
    print("Prompt you would send to the real LLM:")
    print("-" * 40)
    print(build_prompt(q, context))


if __name__ == "__main__":
    main()
