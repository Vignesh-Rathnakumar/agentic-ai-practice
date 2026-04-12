from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import List
import asyncio, json, redis
from core.config import settings

router = APIRouter()

class ConnectionManager:
    def __init__(self):
        self.active: List[WebSocket] = []

    async def connect(self, ws: WebSocket):
        await ws.accept()
        self.active.append(ws)

    def disconnect(self, ws: WebSocket):
        self.active.remove(ws)

    async def broadcast(self, message: str):
        for ws in self.active:
            try:
                await ws.send_text(message)
            except Exception:
                pass

manager = ConnectionManager()

@router.websocket("/events")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    r = redis.from_url(settings.REDIS_URL)
    try:
        while True:
            # Poll Redis list for new events and forward to all clients
            event = r.rpop("ws_events")
            if event:
                await manager.broadcast(event.decode())
            await asyncio.sleep(0.5)
    except WebSocketDisconnect:
        manager.disconnect(websocket)