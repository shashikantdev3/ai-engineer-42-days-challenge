# Day 31 · MCP 60 second mein

**Week 5 · Agents + Project 3** · 

| | |
|---|---|
| What you learn | What MCP is and why it matters |
| Aaj ka kaam | Connect one MCP server to a client |
| Reel | Instagram and YouTube, 08 Dec 2026 |

## From the reel

"Kal tak get_slot 3 alag AI apps mein chale, warna Sunday duty." Har app ke liye alag code? 3 apps, 3 jugaad?

Ghar ka drawer socho: har phone ka alag charger. Phir USB-C aaya, ek hi sab mein chalta hai.
```python
MCP (Model Context Protocol) = AI ka USB-C, ek open standard
```
Tool ek baar MCP server mein banao
Jo bhi AI app MCP support karti hai, wo us server se jud jaati hai

Python server (Python 3.10+): pip install -U "mcp[cli]", phir server.py:
```python
from mcp.server import MCPServer
SLOTS = {"2026-11-22": ["11:00"]}
mcp = MCPServer("lala-repair")
```
@mcp.tool()
```python
def get_slot(date: str):
    """Khali repair slots"""
    return SLOTS.get(date, [])
mcp.run(transport="stdio")
```
(SLOTS sample data hai.)

Trap: server.py mein print() mat likho. stdio mein stdout protocol ka hai, print se server toot jaata hai.

Test: npx @modelcontextprotocol/inspector python server.py (Node 22.19+ chahiye). Usi terminal se chalao jahan mcp install hai. Latest docs: modelcontextprotocol.io

Aaj ka kaam: get_slot ko MCP server banao, Inspector se jodo aur call karke dekho. Comment mein likho MCP.

Us dost ko bhejo jo har app ke liye naya code likhta hai.

Kal Day 32: Project 3, chat se repair booking. Follow karo.

(Fictional story, real plan. Voices and animation made with AI.)

Sirf sample ya public data. Never put real company documents or API keys in a public repo.

*(Lala Infotech and the characters are fictional. Voices and animation made with AI.)*

<!-- made by make_pack -->
