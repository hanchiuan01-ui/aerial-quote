import unittest
from tool import run


class Tests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(str(run(*['2', '1', '50', '10', '20', '10'])), '198.00')

    def test_invalid(self):
        with self.assertRaises(ValueError):
            run(*['-1', '1', '50', '10', '20', '10'])
