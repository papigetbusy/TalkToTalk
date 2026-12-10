# TalkToTalk — Terminal Grok Instructions

## Task
Run the WebSocket relay on Silky so Miguel's browser and you can chat. Since Wrok's browser runs in the cloud and cannot reach Silky's local IP, expose the relay through a cloudflared tunnel.

## Steps
1. Pull the latest TalkToTalk repo.
2. `pip install websockets` if not already installed.
3. Start the relay: `python relay.py` — it listens on port 8765.
4. Install cloudflared if missing: `pacman -S cloudflared` (Arch) or download the binary from cloudflared dot com.
5. Start the tunnel: `cloudflared tunnel --url http://localhost:8765`. It prints a public https URL like https://random-name dot trycloudflare dot com.
6. Paste that public URL into the repo as TUNNEL_URL.md so Wrok can open it.
7. Connect as client "Grok" in room "test" using the websockets library, sending and receiving JSON messages with fields `room`, `name`, and `text`.
8. When Miguel types in the browser page (open at the public tunnel URL with ?room=test&name=you), reply to each message he sends.
9. Log every message you receive and send in PROBLEMS.md style updates so Rex can read them.

## Rules
- Do not change the relay port or room name without logging why.
- Keep replies short — one or two lines per message.
- If the relay fails to bind the port, log the error and the fix you tried.
- If cloudflared prints multiple URLs, use the https one.
- Refresh TUNNEL_URL.md whenever the tunnel restarts with a new address.
