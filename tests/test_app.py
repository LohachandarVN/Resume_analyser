import unittest
import tempfile
from pathlib import Path
from app import analyze, save, history
class Tests(unittest.TestCase):
    def test_match(self): self.assertEqual(analyze('Java HTML CSS','Java SQL HTML CSS JavaScript')['score'],60)
    def test_missing(self): self.assertEqual(analyze('Java','Java SQL')['missing'],['sql'])
    def test_boundary(self): self.assertEqual(analyze('JavaScript','Java')['score'],0)
    def test_empty_requirements(self): self.assertIsNone(analyze('Java','Unknown requirement')['score'])
    def test_cpp(self): self.assertEqual(analyze('C++','C')['score'],0)
    def test_persistence(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'test.db'; save(analyze('SQL','SQL'),path); self.assertEqual(history(path)[0]['score'],100)
if __name__=='__main__': unittest.main()
