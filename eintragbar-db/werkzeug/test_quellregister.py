import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import quellregister as q


class RegisterTests(unittest.TestCase):
    def test_foreign_database_untouched(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'old.db'
            with sqlite3.connect(p) as db:
                db.execute('CREATE TABLE existing(value)')
            db.close()
            before = p.read_bytes()
            with self.assertRaises(ValueError):
                q.connect(p)
            self.assertEqual(before, p.read_bytes())

    def test_duplicate_content_preserves_paths(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'a.pdf').write_bytes(b'example')
            (root / 'b.pdf').write_bytes(b'example')
            with q.connect(root / 'audit.sqlite') as db:
                report = q.inventory(db, root)
                self.assertEqual(report['pdf_dateien'], 2)
                self.assertEqual(report['eindeutige_inhalte'], 1)
                self.assertEqual(db.execute('SELECT count(*) FROM location').fetchone()[0], 2)
            db.close()

    def test_repeated_occurrences_not_collapsed(self):
        class Page:
            chars = [dict(text='7', x0=x, top=0, x1=x+1, bottom=2) for x in (0, 5)]
            images = lines = rects = curves = []
        rows = q.page_regions(Page())
        self.assertEqual(len(rows), 2)
        self.assertNotEqual(rows[0][1], rows[1][1])
        self.assertTrue(all(r[3] == 'uninterpreted' for r in rows))

    def test_failed_extraction_rolls_back(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            source = root / 'bad.pdf'
            source.write_bytes(b'broken')
            with q.connect(root / 'audit.sqlite') as db:
                with patch('pdfplumber.open', side_effect=ValueError('bad PDF')):
                    with self.assertRaises(ValueError):
                        q.extract(db, source)
                self.assertEqual(db.execute('SELECT count(*) FROM source').fetchone()[0], 0)
            db.close()


if __name__ == '__main__':
    unittest.main()
