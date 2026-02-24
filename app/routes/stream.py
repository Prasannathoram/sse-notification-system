from fastapi import APIRouter, Request, HTTPException
from sqlalchemy import text
from sse_starlette.sse import EventSourceResponse
from app.db import AsyncSessionLocal
from app.connections import add_connection, remove_connection
from app.utils.heartbeat import HEARTBEAT_INTERVAL
import asyncio, json

router = APIRouter()

@router.get("/stream")
async def stream(request: Request, userId: int, channels: str):

    requested_channels = channels.split(",")
    last_event_id = request.headers.get("Last-Event-ID")

    # Validate subscriptions
    async with AsyncSessionLocal() as session:
        result = await session.execute(
            text("""
                SELECT channel FROM user_subscriptions
                WHERE user_id=:u
            """),
            {"u": userId}
        )
        allowed = [r.channel for r in result.fetchall()]

    for ch in requested_channels:
        if ch not in allowed:
            raise HTTPException(status_code=403, detail=f"Not subscribed to {ch}")

    async def generator():

        # Replay
        if last_event_id:
            async with AsyncSessionLocal() as session:
                result = await session.execute(
                    text("""
                        SELECT id,event_type,payload
                        FROM events
                        WHERE channel = ANY(:channels)
                        AND id > :id
                        ORDER BY id ASC
                    """),
                    {"channels": requested_channels, "id": int(last_event_id)}
                )

                for row in result.fetchall():
                    yield {
                        "id": str(row.id),
                        "event": row.event_type,
                        "data": json.dumps(row.payload)
                    }

        queue = asyncio.Queue()

        for ch in requested_channels:
            add_connection(ch, queue)

        try:
            while True:
                if await request.is_disconnected():
                    break

                try:
                    event = await asyncio.wait_for(
                        queue.get(),
                        timeout=HEARTBEAT_INTERVAL
                    )
                    yield event
                except asyncio.TimeoutError:
                    yield {"comment": "heartbeat"}

        finally:
            for ch in requested_channels:
                remove_connection(ch, queue)

    return EventSourceResponse(generator())