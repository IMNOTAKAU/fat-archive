"""Load a versioned copy into PostgreSQL using FAT_ARCHIVE_DSN."""

import os

import psycopg
from psycopg.types.json import Jsonb

from archive import collect, fingerprint


def main():
    rows, links, questions = collect()
    revision = fingerprint()
    with psycopg.connect(os.environ["FAT_ARCHIVE_DSN"]) as db, db.cursor() as c:
        c.execute("""
            CREATE SCHEMA IF NOT EXISTS fat_archive;
            CREATE TABLE IF NOT EXISTS fat_archive.tests(
                revision text, id text, test jsonb NOT NULL, PRIMARY KEY(revision,id)
            );
            CREATE INDEX IF NOT EXISTS archive_words ON fat_archive.tests USING gin(
                to_tsvector('english', (test->>'question') || ' ' || (test->>'result'))
            );
            CREATE TABLE IF NOT EXISTS fat_archive.connections(
                revision text, origin text, target text, relation text, reason text,
                PRIMARY KEY(revision,origin,target,relation),
                FOREIGN KEY(revision,origin) REFERENCES fat_archive.tests(revision,id),
                FOREIGN KEY(revision,target) REFERENCES fat_archive.tests(revision,id)
            );
            CREATE TABLE IF NOT EXISTS fat_archive.questions(
                revision text, id text, proposal jsonb NOT NULL, PRIMARY KEY(revision,id)
            );
        """)
        c.executemany(
            "INSERT INTO fat_archive.tests VALUES (%s,%s,%s) ON CONFLICT DO NOTHING",
            [(revision, k, Jsonb(v)) for k, v in rows.items()],
        )
        c.executemany(
            "INSERT INTO fat_archive.connections VALUES (%s,%s,%s,%s,%s) ON CONFLICT DO NOTHING",
            [(revision, x["from"], x["to"], x["relation"], x["reason"]) for x in links],
        )
        c.executemany(
            "INSERT INTO fat_archive.questions VALUES (%s,%s,%s) ON CONFLICT DO NOTHING",
            [(revision, x["id"], Jsonb(x)) for x in questions],
        )
        for table, items in [
            ("tests", rows),
            ("connections", links),
            ("questions", questions),
        ]:
            c.execute(
                psycopg.sql.SQL(
                    "SELECT count(*) FROM fat_archive.{} WHERE revision=%s"
                ).format(psycopg.sql.Identifier(table)),
                (revision,),
            )
            if c.fetchone()[0] != len(items):
                raise ValueError("Mirror differs from input")
    print(revision, len(rows), "tests")


if __name__ == "__main__":
    main()
