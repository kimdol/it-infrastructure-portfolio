from pathlib import Path
import sqlite3
import unittest


def write_article(
    conn: sqlite3.Connection, article_id: int, title: str, body: str
) -> None:
    with conn:
        conn.execute(
            "INSERT INTO article (article_id, title) VALUES (?, ?)",
            (article_id, title),
        )
        conn.execute(
            "INSERT INTO article_content (article_id, body) VALUES (?, ?)",
            (article_id, body),
        )


class ArticleTransactionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.conn = sqlite3.connect(":memory:")
        self.addCleanup(self.conn.close)
        self.conn.execute("PRAGMA foreign_keys = ON")
        schema = Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")
        self.conn.executescript(schema)

    def articles(self) -> list[tuple]:
        return self.conn.execute(
            """
            SELECT a.article_id, a.title, c.body
            FROM article AS a
            LEFT JOIN article_content AS c USING (article_id)
            ORDER BY a.article_id
            """
        ).fetchall()

    def test_commit_stores_title_and_body(self) -> None:
        write_article(self.conn, 1, "Lab status", "All switches reachable.")
        self.assertEqual(self.articles(), [(1, "Lab status", "All switches reachable.")])

    def test_body_failure_rolls_back_title_and_allows_retry(self) -> None:
        with self.assertRaises(sqlite3.IntegrityError):
            write_article(self.conn, 2, "Lab status", " ")

        self.assertEqual(self.articles(), [])
        write_article(self.conn, 2, "Lab status", "Retry confirmed.")
        self.assertEqual(self.articles(), [(2, "Lab status", "Retry confirmed.")])

    def test_duplicate_key_preserves_committed_article(self) -> None:
        write_article(self.conn, 3, "Original", "Original body.")
        with self.assertRaises(sqlite3.IntegrityError):
            write_article(self.conn, 3, "Duplicate", "New body.")

        self.assertEqual(self.articles(), [(3, "Original", "Original body.")])

    def test_foreign_key_rejects_orphan_content(self) -> None:
        with self.assertRaises(sqlite3.IntegrityError), self.conn:
            self.conn.execute(
                "INSERT INTO article_content VALUES (?, ?)",
                (6, "No matching article."),
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
