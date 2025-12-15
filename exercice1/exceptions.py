# exceptions.py
class SoldeInsuffisantException(Exception):
    """Exception levée lorsque le solde est insuffisant pour un retrait."""
    def __init__(self, message):
        super().__init__(message)


class MontantNegatifException(Exception):
    """Exception levée lorsqu'on essaie de déposer un montant négatif."""
    def __init__(self, message):
        super().__init__(message)
