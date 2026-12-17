import unittest
from main import efisiensi
class T(unittest.TestCase):
    def test_efisiensi(self): self.assertEqual(efisiensi(160,8,25),(20.0,80.0))
if __name__=="__main__": unittest.main()
