# Day 32 · Project 3: Repair Booking Agent

**Week 5 · Agents + Project 3** · 

| | |
|---|---|
| What you learn | Build P3 part 1 |
| Aaj ka kaam | The agent books a slot from chat |
| Reel | Instagram and YouTube, 09 Dec 2026 |

## From the reel

"AC repair ke liye 10 call, phir bhi slot nahi. Kal tak chat se booking chalao, warna Saturday duty." Project 3 shuru.

P3 Repair Booking Agent = Lala ki repair shop ka munshi, par AI:
```python
get_slot(date): register dekho, khali slot batao
book_slot(date, slot, naam): naam likho
```
Loop: LLM tool maange, tumhara code chalaye, result wapas LLM ko, jab tak final reply na aaye.

Jawab: AI tab tak tool maangta hai jab tak kaam pura na ho. Pehle get_slot, phir book_slot, phir reply. Yahi loop agent hai. LLM sirf maangta hai, chalata tumhara code hai.

Trap: tool chala ke result wapas nahi bheja, toh agent atak jaata hai.

P3 ka poora loop (code + sample slots): GitHub Day 32 folder, link bio mein.
Docs: ai.google.dev/gemini-api/docs/function-calling

Aaj ka kaam: sample slots ke saath agent banao aur chat se 1 booking karo. Sirf fake naam, fake number. Comment mein likho BOOKED.

Us dost ko bhejo jo 10 call karke bhi slot nahi le paaya.

Kal Day 33: agent ne bina pooche booking kar di toh? Insaan ki approval. Follow karo.

(Fictional story, real plan. Voices and animation made with AI.)

## Code

P3 ka loop (pip install -U google-genai; client: Day 9; sirf sample data)
```python
import json
SLOTS = {"2026-11-22": ["11:00", "15:00"]}
def get_slot(date):
    return SLOTS.get(date, [])
def book_slot(date, slot, naam):
    SLOTS[date].remove(slot)
    return "Booked"
def mk_tool(name, desc, *args):
    p = {a: {"type": "string"} for a in args}
    return {"type": "function", "name": name, "description": desc,
            "parameters": {"type": "object", "properties": p, "required": list(args)}}
TOOLS = [mk_tool("get_slot", "Khali repair slots. date: YYYY-MM-DD", "date"),
         mk_tool("book_slot", "Slot book karo", "date", "slot", "naam")]
FUNCS = {"get_slot": get_slot, "book_slot": book_slot}
M = "YAHAN_MODEL_ID"   # current model id docs se copy karo
msg = "2026-11-22 ko 11:00 ka repair slot book karo. Naam: Rahul"
r = client.interactions.create(model=M, input=msg, tools=TOOLS)
while True:
    calls = [s for s in r.steps if s.type == "function_call"]
    if not calls:
        break
    res = [{"type": "function_result", "name": s.name, "call_id": s.id,
            "result": [{"type": "text", "text": json.dumps(FUNCS[s.name](**s.arguments))}]}
           for s in calls]
    r = client.interactions.create(model=M, input=res, tools=TOOLS,
                                   previous_interaction_id=r.id)
print(r.output_text)
```

Sirf sample ya public data. Never put real company documents or API keys in a public repo.

*(Lala Infotech and the characters are fictional. Voices and animation made with AI.)*

<!-- made by make_pack -->
