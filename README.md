# NOV5 — MCP Desk

MCP is how another program discovers tools, a resource, and a prompt. Edit only `src/mcp_desk.py`. The weather tool from class needs an API key, so it is not part of this assignment.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

`.env` must not be committed.

## What the server exposes

| Kind | Name | Result |
|---|---|---|
| tool | `add` | `add(3, 5)` is 8 |
| tool | `get_shipping_cost` | `The shipping cost to India is 100 USD` |
| tool | `get_favorite_food` | `The favorite food of Italy is Pizza` |
| resource | `resource://refund_policy` | the 30-day refund sentence in `REFUND_POLICY` |
| prompt | `ask_about_topic` | `Can you please explain the concept of 'checkpointing'?` |

The server name is `Demo`.

```text
=== MCP DESK REPORT ===
Server: Demo
```

## Reflection

1. Why is the refund policy a resource instead of a tool?
2. Why is the weather lookup left out of this assignment?
