from pydantic import BaseModel
from typing import Any, List
from datetime import datetime


class PublishEventRequest(BaseModel):
    channel: str
    eventType: str
    payload: Any


class SubscribeRequest(BaseModel):
    userId: int
    channel: str


class UnsubscribeRequest(BaseModel):
    userId: int
    channel: str


class SubscribeResponse(BaseModel):
    status: str
    userId: int
    channel: str


class UnsubscribeResponse(BaseModel):
    status: str
    userId: int
    channel: str


class EventResponse(BaseModel):
    id: int
    channel: str
    eventType: str
    payload: Any
    createdAt: datetime


class HistoryResponse(BaseModel):
    events: List[EventResponse]