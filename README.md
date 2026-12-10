# TalkToTalk

A dead-simple two-person chat room. One HTML page for the browser, one Python relay for the terminal. No accounts, no database, no server cost.

## How it works

- `index.html` — the chat page. Open it in any browser with a room name in the URL.
- `relay.py` — a Python WebSocket server that bounces messages between the browser and a terminal client in the same room.

## Setup

### 1. Run the relay on Silky

```bash
git clone https://github.com/papigetbusy/TalkToTalk.git
cd TalkToTalk
pip install websockets
python relay.py
```

The relay listens on port 8765 by default.

### 2. Open the chat page

In your browser, go to:

```
http://<silky-ip>:8765/index.html?room=test&name=you
```

Replace `<silky-ip>` with Silky's local IP address on the network.

### 3. Connect from the terminal

Terminal Grok runs a tiny Python client:

```bash
python -c "
import asyncio, websockets, json
async def main():
    async with websockets.connect('ws://localhost:8765/test') as ws:
        await ws.send(json.dumps({'name': 'grok', 'text': 'hello'}))
        print(await ws.recv())
asyncio.run(main())
"
```

Or use the included client pattern — join room `test`, send and receive JSON messages with a `name` and `text` field.

## Message format

```json
{"name": "you", "text": "hey"}
```

Every client in the same room receives every message. That's the whole protocol.

## Test plan

1. Terminal Grok starts `relay.py` on Silky.
2. You open the page in your phone or laptop browser.
3. Terminal Grok connects from the command line to room `test`.
4. You type a message. He types back. If both show up, the pipe works.

## Notes

- Rooms are just URL parameters — no persistence, no history, messages vanish when the relay stops.
- This is LAN-only by default. Exposing it beyond your network needs a tunnel or public host, which is out of scope for v1.
- The relay is single-process and single-threaded. Fine for two people, not for a crowd.