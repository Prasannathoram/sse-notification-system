from fastapi import FastAPI
from app.routes import publish, subscribe, unsubscribe, stream, history

app = FastAPI()

app.include_router(publish.router, prefix="/api/events")
app.include_router(subscribe.router, prefix="/api/events/channels")
app.include_router(unsubscribe.router, prefix="/api/events/channels")
app.include_router(stream.router, prefix="/api/events")
app.include_router(history.router, prefix="/api/events")


@app.get("/health")
def health():
    return {"status": "ok"}