CREATE TABLE IF NOT EXISTS guide_values (
  account TEXT NOT NULL,
  profile TEXT NOT NULL,
  field TEXT NOT NULL,
  value TEXT NOT NULL,
  PRIMARY KEY (account, profile, field)
);
