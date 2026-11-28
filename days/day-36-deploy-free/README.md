# Day 36 · Free mein live karo: deploy

**Week 6 · Ship and get interview-ready** · 

| | |
|---|---|
| What you learn | Deploy one project on a free host |
| Aaj ka kaam | Get one live link |
| Reel | Instagram and YouTube, 13 Dec 2026 |

## From the reel

"Client ko kal 11 baje P3 dikhana hai. Link bhejo!" Project laptop pe pada hai? Aaj main road pe laao.

```python
Deploy = dukaan ko gali se main road pe laana: ek public link.
```
Streamlit Community Cloud pe 3 step: GitHub repo jodo, app.py + requirements.txt, Deploy.

```python
app.py (agent: Day 32 ka loop, ek function mein):
import streamlit as st
msg = st.chat_input("Booking?")
if msg:
    st.write(agent(msg))
```

Trap: key code mein daali aur GitHub pe push? Key gayi.
Jawab: key Secrets mein rakho (app ki Advanced settings), code mein st.secrets["GEMINI_API_KEY"] se padho. secrets.toml ko .gitignore mein daalo.
Free app kuch der use na ho to so jaata hai, link kholne pe jaag jaata hai. Demo ke liye theek hai.
Public link koi bhi khol sakta hai: sirf sample data, company ka kabhi nahi.

Aaj ka kaam:
✅ P3 live karo
✅ Key sirf Secrets mein
✅ Live link README mein sabse upar

Ho jaye to comment mein likho LIVE.
Us dost ko bhejo jiska project laptop pe so raha hai.

Kal Day 37: README jo pehli nazar mein proof dikhaye. Follow karo.

(Fictional story, real plan. Voices and animation made with AI.)

Sirf sample ya public data. Never put real company documents or API keys in a public repo.

*(Lala Infotech and the characters are fictional. Voices and animation made with AI.)*

<!-- made by make_pack -->
