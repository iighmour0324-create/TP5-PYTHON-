# main.py
from evenement import Evenement
from exceptions import ReservationException

def main():
    event = Evenement("Concert", 5)

    # Test 1: nom vide
    try:
        event.reserver("", 2)
    except ReservationException as e:
        print("Erreur:", e)

    # Test 2: nombre de places invalide
    try:
        event.reserver("Alice", 0)
    except ReservationException as e:
        print("Erreur:", e)

    # Test 3: réservation normale
    try:
        event.reserver("Bob", 3)
    except ReservationException as e:
        print("Erreur:", e)

    # Test 4: dépassement de capacité
    try:
        event.reserver("Charlie", 3)
    except ReservationException as e:
        print("Erreur:", e)

    # Affichage final
    event.afficher()

if __name__ == "__main__":
    main()
