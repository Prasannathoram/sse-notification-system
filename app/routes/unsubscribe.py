from fastapi import APIRouter
from sqlalchemy import text
from app.db import AsyncSessionLocal
from app.schemas import UnsubscribeRequest, UnsubscribeResponse

router = APIRouter()

@router.post("/unsubscribe", response_model=UnsubscribeResponse)
async def unsubscribe(body: UnsubscribeRequest):

    async with AsyncSessionLocal() as session:
        await session.execute(
            text("""
                DELETE FROM user_subscriptions
                WHERE user_id=:u AND channel=:c
            """),
            {"u": body.userId, "c": body.channel}
        )
        await session.commit()

    return {
        "status": "unsubscribed",
        "userId": body.userId,
        "channel": body.channel
    }