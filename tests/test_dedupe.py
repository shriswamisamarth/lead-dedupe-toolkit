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

    def test_distinct_leads_kept(self):
        unique, dup = dedupe([
            {"name": "A", "email": "a@example.com"},
            {"name": "B", "email": "b@example.com"},
        ])
        self.assertEqual((len(unique), dup), (2, 0))

if __name__ == "__main__":
    unittest.main()
