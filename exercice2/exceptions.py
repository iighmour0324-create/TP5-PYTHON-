# exceptions.py
class ReservationException(Exception):
    """Exception de base pour les erreurs de réservation"""
    def __init__(self, message):
        super().__init__(message)

class CapaciteDepasseeException(ReservationException):
    """Levée lorsque la capacité maximale est dépassée"""
    pass

class NombreInvalideException(ReservationException):
    """Levée lorsqu'un nombre de places invalide est fourni"""
    pass

class NomClientInvalideException(ReservationException):
    """Levée lorsqu'un nom de client invalide est fourni"""
    pass
