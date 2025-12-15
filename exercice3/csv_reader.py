# csv_reader.py
import csv
from csv_exceptions import FichierIntrouvableException, LigneInvalideException, PrixNegatifException

def charger_csv(chemin: str):
    """
    Lit un fichier CSV et renvoie une liste de dictionnaires {"id":..., "nom":..., "prix":...}
    Lève des exceptions personnalisées en cas d'erreurs.
    """
    articles = []

    try:
        with open(chemin, newline='', encoding='utf-8') as fichier:
            lecteur = csv.reader(fichier, delimiter=';')
            for numero_ligne, ligne in enumerate(lecteur, start=1):
                if not ligne or all(cell.strip() == "" for cell in ligne):
                    continue  # ignorer les lignes vides
                if len(ligne) != 3:
                    raise LigneInvalideException(f"Ligne {numero_ligne} invalide : {ligne}")
                id_, nom, prix_str = ligne
                try:
                    prix = float(prix_str)
                    if prix <= 0:
                        raise PrixNegatifException(f"Ligne {numero_ligne} : prix négatif ou nul ({prix})")
                except ValueError:
                    raise PrixNegatifException(f"Ligne {numero_ligne} : prix non numérique ({prix_str})")
                
                articles.append({"id": id_.strip(), "nom": nom.strip(), "prix": prix})
    except FileNotFoundError:
        raise FichierIntrouvableException(f"Fichier introuvable : {chemin}")

    return articles
