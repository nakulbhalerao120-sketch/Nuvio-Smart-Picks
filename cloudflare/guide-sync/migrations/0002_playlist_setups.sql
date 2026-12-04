CREATE TABLE playlist_setups (
  account TEXT PRIMARY KEY,
  revision INTEGER NOT NULL,
  encrypted TEXT NOT NULL,
  previous TEXT
);
