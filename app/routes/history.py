from fastapi import APIRouter
from sqlalchemy import text
from app.db import AsyncSessionLocal
from app.schemas import HistoryResponse

router = APIRouter()

@router.get("/history", response_model=HistoryResponse)
async def history(channel: str, afterId: int = 0, limit: int = 50):

    async with AsyncSessionLocal() as session:
        result = await session.execute(
            text("""
                SELECT id, channel, event_type, payload, created_at
                FROM events
                WHERE channel=:c AND id>:id
                ORDER BY id ASC
                LIMIT :l
            """),
            {"c": channel, "id": afterId, "l": limit}
        )

        rows = result.fetchall()

    return {
        "events": [
            {
                "id": r.id,
                "channel": r.channel,
                "eventType": r.event_type,
                "payload": r.payload,
                "createdAt": r.created_at
            }
            for r in rows
        ]
    }