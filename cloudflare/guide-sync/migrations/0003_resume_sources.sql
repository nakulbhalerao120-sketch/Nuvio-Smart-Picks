CREATE TABLE IF NOT EXISTS resume_sources (
  account TEXT NOT NULL,
  media TEXT NOT NULL,
  fingerprints TEXT NOT NULL,
  saved INTEGER NOT NULL,
  PRIMARY KEY (account,media)
);
CREATE INDEX IF NOT EXISTS resume_source_age ON resume_sources(account,saved);
