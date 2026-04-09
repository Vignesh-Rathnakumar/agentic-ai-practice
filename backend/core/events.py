import redis
import json
from core.config import settings

r = redis.from_url(settings.REDIS_URL)

def publish_event(channel: str, data: dict):
    r.publish(channel, json.dumps(data))

def push_ws_event(data: dict):
    r.lpush("ws_events", json.dumps(data))
