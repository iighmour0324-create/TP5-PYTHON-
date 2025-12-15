# csv_exceptions.py

class CsvException(Exception):
    """Exception de base pour le traitement CSV"""
    def __init__(self, message):
        super().__init__(message)

class FichierIntrouvableException(CsvException):
    """Levée lorsque le fichier CSV est introuvable"""
    pass

class LigneInvalideException(CsvException):
    """Levée lorsqu'une ligne ne respecte pas le format attendu"""
    pass

class PrixNegatifException(CsvException):
    """Levée lorsqu'un prix n'est pas numérique ou négatif"""
    pass
