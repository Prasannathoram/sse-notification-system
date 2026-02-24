from fastapi import APIRouter, HTTPException
from sqlalchemy import text
from app.db import AsyncSessionLocal
from app.schemas import PublishEventRequest
from app.connections import get_connections
import json

router = APIRouter()

@router.post("/publish", status_code=202)
async def publish_event(body: PublishEventRequest):

    if not body.channel or not body.eventType:
        raise HTTPException(status_code=400)

    async with AsyncSessionLocal() as session:
        result = await session.execute(
            text("""
                INSERT INTO events(channel,event_type,payload)
                VALUES(:c,:e,:p)
                RETURNING id
            """),
            {
                "c": body.channel,
                "e": body.eventType,
                "p": json.dumps(body.payload)
            }
        )
        await session.commit()
        event_id = result.scalar()

    for queue in get_connections(body.channel):
        await queue.put({
            "id": str(event_id),
            "event": body.eventType,
            "data": json.dumps(body.payload)
        })