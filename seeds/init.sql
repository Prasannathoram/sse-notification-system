CREATE TABLE users (
  id INT PRIMARY KEY,
  name TEXT
);

INSERT INTO users VALUES
(1,'User1'),
(2,'User2');

CREATE TABLE events (
  id BIGSERIAL PRIMARY KEY,
  channel VARCHAR(255) NOT NULL,
  event_type VARCHAR(255) NOT NULL,
  payload JSONB NOT NULL,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_channel_id ON events(channel, id);

CREATE TABLE user_subscriptions (
  user_id INT NOT NULL,
  channel VARCHAR(255) NOT NULL,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  PRIMARY KEY (user_id, channel)
);

INSERT INTO user_subscriptions VALUES
(1,'alerts'),
(1,'test-stream-channel'),
(2,'notifications');