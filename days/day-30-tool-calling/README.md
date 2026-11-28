# Day 30 · Agent ko auzaar do: tool calling

**Week 5 · Agents + Project 3** · 

| | |
|---|---|
| What you learn | Function / tool calling |
| Aaj ka kaam | Build one tool: get_slot(date) |
| Reel | Instagram and YouTube, 07 Dec 2026 |

## From the reel

"Customer pooch rahe kal slot hai, aur bot bas 'shayad' bolta hai!" Aaj bot ko haath diye: tools.

```python
Mistri (LLM) bolta hai kaunsa auzaar. Chhotu (tumhara code) chalata hai.
```
Tool ki pehchaan 3 cheezein: naam, kaam (description), parameters.
LLM ko tools=[tool] do, phir r.steps mein type == "function_call" dhoondo: s.name, s.arguments.
Trap: LLM khud function nahi chalata. Sirf maangta hai. Chalata tumhara code hai: get_slot(**s.arguments).
Jawab: LLM tool ko description se pehchaanta hai. Naam aur kaam saaf likho.

```python
Code (client: Day 9, sirf sample data):
SLOTS = {"2026-11-22": ["11:00"]}
def get_slot(date):
    return SLOTS.get(date, [])
tool = {"type": "function", "name": "get_slot",
        "description": "Khali repair slots. date: YYYY-MM-DD",
        "parameters": {"type": "object", "properties": {"date": {"type": "string"}}, "required": ["date"]}}
r = client.interactions.create(model=M, input="22 Nov ko slot hai?", tools=[tool])
for s in r.steps:
    if s.type == "function_call":
        print(s.name, s.arguments)
        print(get_slot(**s.arguments))
```
Result wapas LLM ko kaise bhejte hain: Day 32. Docs: ai.google.dev/gemini-api/docs/function-calling

Aaj ka kaam:
✅ sample SLOTS ke saath get_slot(date) likho
✅ LLM se call karwao, arguments print karo
✅ function khud chalao
Sirf sample data. Company ka kabhi nahi.

Ho jaye to comment mein likho TOOL.
Us dost ko bhejo jiska bot sirf baatein karta hai.

Kal Day 31: har app ke liye alag tool code? Follow karo.

(Fictional story, real plan. Voices and animation made with AI.)

Sirf sample ya public data. Never put real company documents or API keys in a public repo.

*(Lala Infotech and the characters are fictional. Voices and animation made with AI.)*

<!-- made by make_pack -->
