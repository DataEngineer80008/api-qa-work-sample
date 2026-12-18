CREATE TABLE subscriptions (
  id TEXT PRIMARY KEY,
  status TEXT NOT NULL CHECK(status IN ('ACTIVE','EXPIRED')),
  plan TEXT NOT NULL
);
INSERT INTO subscriptions VALUES
('sub-1001','ACTIVE','STANDARD'), ('sub-1002','EXPIRED','STANDARD');
-- Backend validation: compare results against API response
SELECT id,status,plan FROM subscriptions WHERE id='sub-1001';
SELECT id,status,plan FROM subscriptions WHERE id='sub-1002';
-- Expected zero rows: duplicate IDs
SELECT id, COUNT(*) AS duplicates FROM subscriptions GROUP BY id HAVING COUNT(*) > 1;
