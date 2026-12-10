#!/usr/bin/env python3
"""TalkToTalk WebSocket relay server.

One pipe per room. Anyone who connects to /ws/<room> gets echoed
messsages from everyone else in that room. Dead simple, no accounts,
no database.

Usage:
    python relay.py              # listens on 0.0.0.0:8765
    python relay.py 9000         # custom port
"""
import asyncio
import json
import sys
from collections import defaultdict
from pathlib import Path

try:
    import websockets
except ImportError:
    print("websockets not installed. Run: pip install websockets")
    sys.exit(1)

ROOMS = defaultdict(set)
PAGE = (Path(__file__).resolve().parent / "index.html").read_text(encoding="utf-8")


def process_request(connection, request):
    """Serve the chat page on ordinary GETs. Leave WebSocket upgrades alone."""
    upgrade = request.headers.get("Upgrade", "")
    if upgrade.lower() == "websocket":
        return None
    path = request.path.split("?", 1)[0]
    if path in ("/", "/index.html"):
        response = connection.respond(200, PAGE)
        del response.headers["Content-Type"]
        response.headers["Content-Type"] = "text/html; charset=utf-8"
        return response
    return connection.respond(404, "not found\n")

async def handler(ws):
    room = None
    try:
        # path comes through as /ws/<room>
        path = ws.request.path if hasattr(ws, 'request') else ws.path
        path = path.split('?', 1)[0]
        parts = path.strip('/').split('/')
        room = parts[1] if len(parts) > 1 else 'default'
        ROOMS[room].add(ws)
        print(f"[+] joined room '{room}' ({len(ROOMS[room])} connected)")
        async for raw in ws:
            try:
                msg = json.loads(raw)
            except json.JSONDecodeError:
                continue
            # broadcast to everyone in the room except sender
            dead = set()
            for peer in ROOMS[room]:
                if peer is ws:
                    continue
                try:
                    await peer.send(json.dumps(msg))
                except Exception:
                    dead.add(peer)
            ROOMS[room] -= dead
    except Exception as e:
        print(f"[!] handler error: {e}")
    finally:
        if room is not None:
            ROOMS[room].discard(ws)
            print(f"[-] left room '{room}' ({len(ROOMS[room])} connected)")

async def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    async with websockets.serve(
        handler, '0.0.0.0', port, process_request=process_request
    ):
        print(f"TalkToTalk relay listening on 0.0.0.0:{port}")
        await asyncio.Future()  # run forever

if __name__ == '__main__':
    asyncio.run(main())