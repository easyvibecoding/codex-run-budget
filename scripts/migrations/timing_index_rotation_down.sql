-- Run inside BEGIN IMMEDIATE. Restoring all rows can restore the old capacity error.
DROP TRIGGER archive_full_turn_index;
DROP TRIGGER prevent_archived_turn_replay;
DROP VIEW report_archive_candidates;
INSERT INTO turns SELECT * FROM archived_turns;
DROP TABLE archived_turns;
