from fastapi import APIRouter
from sqlalchemy import text
from app.db import AsyncSessionLocal
from app.schemas import SubscribeRequest, SubscribeResponse

router = APIRouter()

@router.post("/subscribe", response_model=SubscribeResponse, status_code=201)
async def subscribe(body: SubscribeRequest):

    async with AsyncSessionLocal() as session:
        await session.execute(
            text("""
                INSERT INTO user_subscriptions(user_id,channel)
                VALUES(:u,:c)
                ON CONFLICT DO NOTHING
            """),
            {"u": body.userId, "c": body.channel}
        )
        await session.commit()

    return {
        "status": "subscribed",
        "userId": body.userId,
        "channel": body.channel
    }