import sys, unittest
sys.path.insert(0, "src")
from lead_dedupe import dedupe

class DedupeTest(unittest.TestCase):
    def test_email_case_insensitive_and_merges(self):
        unique, dup = dedupe([
            {"name": "Asha", "email": "Asha@Example.com"},
            {"name": "Asha K", "email": "asha@example.com", "phone": "9000000000"},
        ])
        self.assertEqual((len(unique), dup), (1, 1))
        self.assertEqual(unique[0]["phone"], "9000000000")

    def test_phone_formats_match(self):
        unique, dup = dedupe([
            {"name": "Raj", "phone": "+91 90000-00000"},
            {"name": "Raj", "phone": "919000000000"},
        ])
        self.assertEqual((len(unique), dup), (1, 1))

    def test_cyrillic_names_match_ignoring_case(self):
        first = {"company": "Demo", "name": "ТЕСТ"}
        unique, dup = dedupe([first, {"company": "Demo", "name": "тест"}])
        self.assertEqual((unique, dup), ([first], 1))

    def test_distinct_cyrillic_suffixes_keep_names_separate(self):
        leads = [
            {"company": "Demo", "name": "AБ"},
            {"company": "Demo", "name": "AВ"},
        ]
        self.assertEqual(dedupe(leads), (leads, 0))

    def test_company_and_name_ignore_ascii_punctuation(self):
        unique, dup = dedupe([
            {"company": "Demo, Inc.", "name": "Test_1"},
            {"company": "demo inc", "name": "test-1"},
        ])
        self.assertEqual((len(unique), dup), (1, 1))

    def test_distinct_leads_kept(self):
        unique, dup = dedupe([
            {"name": "A", "email": "a@example.com"},
            {"name": "B", "email": "b@example.com"},
        ])
        self.assertEqual((len(unique), dup), (2, 0))

if __name__ == "__main__":
    unittest.main()
