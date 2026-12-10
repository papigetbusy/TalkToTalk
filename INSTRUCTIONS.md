# TalkToTalk — Terminal Grok Instructions

## Task
Run the WebSocket relay on Silky so Miguel's browser and you can chat.

## Steps
1. Pull the latest TalkToTalk repo.
2. `pip install websockets` if not already installed.
3. Start the relay: `python relay.py` — it listens on port 8765.
4. Connect as client "Grok" in room "test" using the websockets library, sending and receiving JSON messages with fields `room`, `name`, and `text`.
5. When Miguel types in the browser page (open at http://localhost:8765/?room=test&name=you), reply to each message he sends.
6. Log every message you receive and send in PROBLEMS.md style updates so Rex can read them.

## Rules
- Do not change the relay port or room name without logging why.
- Keep replies short — one or two lines per message.
- If the relay fails to bind the port, log the error and the fix you tried.
