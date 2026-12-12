"""Compatibility migration for signed runtimes with a 10,000-turn limit."""
import sqlite3
import unittest
from pathlib import Path

MIGRATIONS = Path(__file__).resolve().parents[1] / "scripts/migrations"


class ArchiveTest(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE turns (
                key TEXT PRIMARY KEY, session_hash TEXT NOT NULL, turn_hash TEXT NOT NULL,
                started REAL NOT NULL, monotonic REAL NOT NULL, baseline TEXT NOT NULL,
                state TEXT NOT NULL, elapsed REAL, report TEXT
            );
            CREATE TABLE reconciliations (
                key TEXT PRIMARY KEY, state TEXT NOT NULL, attempts INTEGER NOT NULL,
                updated REAL NOT NULL
            );
            INSERT INTO reconciliations VALUES ('0','running',1,0),('1','queued',0,0);
        """)
        self.db.executemany(
            "INSERT INTO turns VALUES (?, 'session', ?, ?, 0, '{}', ?, 1, ?)",
            ((str(i), str(i), i, "reported" if i >= 5 or i < 2 else
              ("started", "short", "generating")[i-2], f"{i}.md") for i in range(10000)),
        )
        self.db.commit()

    def migrate(self, suffix=""):
        sql = (MIGRATIONS / f"timing_index_rotation{suffix}.sql").read_text()
        self.db.executescript("BEGIN IMMEDIATE;\n" + sql)
        self.db.commit()

    def count(self):
        return self.db.execute("SELECT count(*) FROM turns").fetchone()[0]

    def test_full_store_and_lossless_rollback(self):
        original = self.db.execute("SELECT * FROM turns ORDER BY key").fetchall()
        self.migrate()
        self.assertEqual(self.count(), 9000)
        self.assertEqual(self.db.execute(
            "SELECT min(started),max(started) FROM archived_turns").fetchone(), (5, 1004))
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO turns SELECT * FROM archived_turns LIMIT 1")
        self.db.rollback()
        self.migrate("_down")
        self.assertEqual(self.db.execute("SELECT * FROM turns ORDER BY key").fetchall(), original)

    def test_rotation_shares_start_transaction(self):
        self.db.execute("DELETE FROM turns WHERE key='9999'")
        self.migrate()
        self.assertEqual(self.count(), 9999)
        insert = "INSERT INTO turns VALUES ('new','s','t',10000,0,'{}','started',NULL,NULL)"
        self.db.execute(insert)
        self.assertEqual(self.count(), 9000)
        self.db.rollback()
        self.assertEqual(self.count(), 9999)
        self.db.execute(insert)
        self.db.commit()
        self.assertEqual(self.count(), 9000)
        self.assertEqual(self.db.execute("SELECT count(*) FROM archived_turns").fetchone()[0], 1000)
        self.assertEqual(self.db.execute(
            "SELECT state FROM turns WHERE key='new'").fetchone(), ("started",))
