# main.py
from compte import CompteBancaire
from exceptions import SoldeInsuffisantException, MontantNegatifException

def main():
    try:
        compte = CompteBancaire("Alice", 100)
        compte.afficher()
        compte.retirer(150)
    except SoldeInsuffisantException as e:
        print("Erreur:", e)

    try:
        compte.deposer(-50)
    except MontantNegatifException as e:
        print("Erreur:", e)

    compte.deposer(200)
    compte.retirer(50)
    compte.afficher()

if __name__ == "__main__":
    main()
