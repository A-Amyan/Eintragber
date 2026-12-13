import unittest
import abdeckungsprobe as a


class CoverageTests(unittest.TestCase):
    def test_duplicate_tires_are_not_unique_evidence(self):
        rows = [('X', None, '225/40R18')]
        result = a.candidates([{'text': '225/40R18 225/40R18'}], rows)
        self.assertEqual(len(result), 2)
        self.assertTrue(all(r['status'] == 'ambiguous_candidate' for r in result))

    def test_no_candidate_does_not_mean_prohibition(self):
        result = a.candidates([{'text': 'Nur hinten: 225/40R18'}], [])
        self.assertEqual(result[0]['status'], 'no_reader_candidate')

    def test_unique_match_is_still_unverified(self):
        result = a.candidates([{'text': '225 / 40 R18'}], [('X', None, '225/40R18')])
        self.assertEqual(result[0]['status'], 'unique_value_candidate_unverified')

    def test_every_character_occurrence_retained(self):
        chars = [(1, 'A', [0, 0, 1, 2]), (2, 'A', [4, 0, 5, 2]),
                 (3, 'B', [0, 8, 1, 10])]
        result = a.lines(chars)
        self.assertEqual(sorted(x for line in result for x in line['members']), [1, 2, 3])
        self.assertEqual(len(result), 2)


if __name__ == '__main__':
    unittest.main()
