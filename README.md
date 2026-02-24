# Real-Time SSE Notification System

This project implements a real-time notification service using **Server-Sent Events (SSE)** with event persistence and replay capability.

The system allows users to subscribe to channels, receive live notifications, replay missed events after reconnection, and query historical events. All events are stored in PostgreSQL for reliability.

The application is fully containerized using Docker and can be started with a single command.

---

## Tech Stack

Backend: FastAPI (Python)
Database: PostgreSQL
Streaming Protocol: Server-Sent Events (SSE)
ORM / DB Access: SQLAlchemy (Async)
Containerization: Docker & Docker Compose

---

## Project Structure

```
sse-notification-system/
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .env.example
├── submission.json
├── README.md
│
├── seeds/
│   └── init.sql
│
└── app/
    │
    ├── main.py
    ├── db.py
    ├── models.py
    ├── schemas.py
    ├── connections.py
    │
    ├── routes/
    │   ├── publish.py
    │   ├── subscribe.py
    │   ├── unsubscribe.py
    │   ├── stream.py
    │   └── history.py
    │
    └── utils/
        └── heartbeat.py
```

---

## Prerequisites

Make sure the following tools are installed:

* Docker
* Docker Compose
* Git

Check installation:

docker --version
docker-compose --version

---

## How to Run the Project

1. Clone the repository

git clone https://github.com/Prasannathoram/sse-notification-system
cd sse-notification-system

2. Start all services

docker-compose up --build

This command will:

* Build the FastAPI backend container
* Start PostgreSQL database
* Run seed SQL scripts automatically
* Expose the application on port 8080

Wait until logs show:

Uvicorn running on [http://0.0.0.0:8080](http://0.0.0.0:8080)
database system is ready to accept connections

---

## Health Check

Open in browser:

[http://localhost:8080/health](http://localhost:8080/health)

Expected response:

{"status":"ok"}

---

## Swagger API Documentation

Open:

[http://localhost:8080/docs](http://localhost:8080/docs)

All endpoints can be tested from this interface.

---

## API Testing Flow

Follow this order to test the system.

---

### 1. Subscribe User

POST /api/events/channels/subscribe

Request body:

{
"userId": 1,
"channel": "alerts"
}

Expected response:

{
"status": "subscribed",
"userId": 1,
"channel": "alerts"
}

---

### 2. Open SSE Stream

Open a new browser tab:

[http://localhost:8080/api/events/stream?userId=1&channels=alerts](http://localhost:8080/api/events/stream?userId=1&channels=alerts)

The page will remain open. This is expected behavior for SSE.

Heartbeat messages will appear periodically:

: heartbeat

or

: ping - timestamp

This confirms the connection is active.

---

### 3. Publish Event

POST /api/events/publish

Request body:

{
"channel": "alerts",
"eventType": "SYSTEM_ALERT",
"payload": {
"message": "Test notification"
}
}

Response:

202 Accepted

Check the stream tab — you should receive:

id: <event_id>
event: SYSTEM_ALERT
data: {"message":"Test notification"}

---

### 4. Event History

GET /api/events/history

Query example:

channel=alerts
afterId=0
limit=5

Returns stored events from the database.

---

### 5. Replay Missed Events

Reconnect using Last-Event-ID header:

curl --no-buffer 
-H "Last-Event-ID: 1" 
"[http://localhost:8080/api/events/stream?userId=1&channels=alerts](http://localhost:8080/api/events/stream?userId=1&channels=alerts)"

The server will replay all missed events.

---

## Database Schema

### events table

id → BIGSERIAL (Primary Key)
channel → VARCHAR(255)
event_type → VARCHAR(255)
payload → JSONB
created_at → TIMESTAMPTZ DEFAULT NOW()

Index created on:

(channel, id)

---

### user_subscriptions table

user_id → INTEGER
channel → VARCHAR(255)
created_at → TIMESTAMPTZ DEFAULT NOW()

Composite Primary Key:

(user_id, channel)

---

## Seed Data

The seed script initializes:

* Users with ID 1 and 2
* Sample subscriptions
* Sample events

This enables immediate testing after setup.

---

## Submission Files Included

The repository contains all required evaluation artifacts:

* docker-compose.yml
* Dockerfile
* .env.example
* submission.json
* seeds/init.sql
* Application source code

---

## Stop the Project

To stop running containers:

Press CTRL + C

Or run:

docker-compose down

---

## Conclusion

* SSE connections remain open continuously
* Heartbeat messages prevent connection timeout
* Events are stored even if no users are connected
* Replay ensures delivery after reconnection
* Entire system runs via Docker — no local DB setup required

---

