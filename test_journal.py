import json
import unittest
from pathlib import Path
from journal import search_notes


class JournalTests(unittest.TestCase):
    def setUp(self):
        self.entries = json.loads(Path(__file__).with_name('notes.json').read_text(encoding='utf-8'))

    def test_all(self):
        self.assertEqual(search_notes(self.entries, ''), self.entries)

    def test_case_insensitive(self):
        self.assertEqual([e['destination'] for e in search_notes(self.entries, 'WUHAN')], ['Wuhan'])

    def test_description(self):
        self.assertEqual([e['destination'] for e in search_notes(self.entries, 'waterfall')], ['Furong'])

    def test_no_match(self):
        self.assertEqual(search_notes(self.entries, 'absent'), [])


if __name__ == '__main__':
    unittest.main()
