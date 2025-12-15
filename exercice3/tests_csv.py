# tests_csv.py
import unittest
from csv_reader import charger_csv
from csv_exceptions import FichierIntrouvableException, LigneInvalideException, PrixNegatifException

class TestCsvReader(unittest.TestCase):

    def test_fichier_inexistant(self):
        # tester que FichierIntrouvableException est levée
        pass

    def test_ligne_invalide(self):
        # tester LigneInvalideException
        pass

    def test_prix_negatif(self):
        # tester PrixNegatifException
        pass

    def test_csv_valide(self):
        # tester la lecture correcte d'un CSV valide
        pass

if __name__ == "__main__":
    unittest.main()
