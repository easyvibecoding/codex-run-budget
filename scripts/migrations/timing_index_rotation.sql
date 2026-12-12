-- For the 0.20.1 timing store only. Run inside BEGIN IMMEDIATE.
CREATE TABLE IF NOT EXISTS reconciliations (
    key TEXT PRIMARY KEY, state TEXT NOT NULL, attempts INTEGER NOT NULL, updated REAL NOT NULL
);
CREATE TABLE archived_turns (
    key TEXT PRIMARY KEY, session_hash TEXT NOT NULL, turn_hash TEXT NOT NULL,
    started REAL NOT NULL, monotonic REAL NOT NULL, baseline TEXT NOT NULL,
    state TEXT NOT NULL CHECK (state = 'reported'), elapsed REAL, report TEXT
);

-- Keep reconciliation claims in place. Only move completed reports, oldest first.
CREATE VIEW report_archive_candidates AS
SELECT t.* FROM turns AS t
WHERE t.state = 'reported' AND t.report IN (t.key || '.md', t.key || '.reconciled.md')
  AND NOT EXISTS (
    SELECT 1 FROM reconciliations AS r
    WHERE r.key = t.key AND r.state IN ('queued', 'running')
  )
ORDER BY t.started, t.key LIMIT 1000;

CREATE TRIGGER prevent_archived_turn_replay BEFORE INSERT ON turns
WHEN EXISTS (SELECT 1 FROM archived_turns WHERE key = NEW.key)
BEGIN
    SELECT RAISE(ABORT, 'turn already archived');
END;

-- The signed runtime checks capacity BEFORE inserting, so rotate on the
-- insert that fills the last slot. The outer transaction owns both writes.
CREATE TRIGGER archive_full_turn_index AFTER INSERT ON turns
WHEN (SELECT count(*) FROM turns) >= 10000
BEGIN
    INSERT INTO archived_turns SELECT * FROM report_archive_candidates;
    DELETE FROM turns WHERE key IN (SELECT key FROM report_archive_candidates);
END;

-- Make space immediately when upgrading a full index.
INSERT INTO archived_turns SELECT * FROM report_archive_candidates
WHERE (SELECT count(*) FROM turns) >= 10000;
DELETE FROM turns WHERE key IN (SELECT key FROM archived_turns);
