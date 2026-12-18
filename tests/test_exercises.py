import unittest
import pandas as pd
from src.exercises import media,frequencias,resumo_turma
class TestExercises(unittest.TestCase):
    def test_media(self):self.assertAlmostEqual(media([6,8]),7)
    def test_invalid(self):
        for x in [[],[11],[-1]]:
            with self.assertRaises(ValueError):media(x)
    def test_frequencies(self):self.assertEqual(frequencias(['a','b','a']),{'a':2,'b':1})
    def test_group(self):self.assertEqual(resumo_turma(pd.DataFrame({'turma':['A','A'],'nota':[6,8]})).loc['A','mean'],7)
