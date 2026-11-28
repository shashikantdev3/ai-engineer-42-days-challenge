# Day 25 · Reranking aur prompt fixes

**Week 4 · Evals and safety** · 

| | |
|---|---|
| What you learn | Rerank, better prompt, re-run evals |
| Aaj ka kaam | Improve the score, note before vs after |
| Reel | Instagram and YouTube, 02 Dec 2026 |

## From the reel

Boss bole "Friday tak score badhao" aur tum bina test kiye naya jugaad laga rahe ho? Weekend khatre mein.

```python
Reranker = interview ka final round. Search shortlist banata hai, reranker sawaal aur har tukda saath padhkar best 3 upar karta hai.
```
Twist: Rahul ke sample test (12 Hinglish sawaal) mein hybrid search 11/12 tha, English reranker ke baad 9/12. Hinglish sawaal, English model.
Isliye har fix ke baad evals dobara. Jo number badhaaye, wahi rakho.

pip install sentence-transformers (pehli baar model download hota hai)
```python
from sentence_transformers import CrossEncoder
ce = CrossEncoder("cross-encoder/ms-marco-MiniLM-L6-v2")
q = "Notice period kitna hai?"
top3 = ce.rank(q, search(q), top_k=3, return_documents=True)   # search() = Day 20
ctx = "\n".join(h["text"] for h in top3)
```
Phir Day 24 ka eval loop dobara chalao.

Prompt fix idea: Day 22 wali line ("Context mein na ho to likho: Policy mein nahi likha").

(11/12 aur 9/12 sirf Rahul ke sample rulebook ke results hain. Tumhara result alag hoga. Sirf sample ya public data, company ka kabhi nahi.)

Aaj ka kaam: reranker aur ek prompt fix try karo, before-after score likho. Comment mein likho BILL.

Us dost ko bhejo jo bina test kiye fix lagata hai.

Kal Day 26: har sawaal ka bill kitna? Follow karo.

(Fictional story, real plan. Voices and animation made with AI.)

Sirf sample ya public data. Never put real company documents or API keys in a public repo.

*(Lala Infotech and the characters are fictional. Voices and animation made with AI.)*

<!-- made by make_pack -->
