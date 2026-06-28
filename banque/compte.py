# banque/compte.py

class ErreurBanque(Exception):
    """Exception personnalisée pour les erreurs bancaires."""
    pass

class CompteBancaire:
    banque_nom = "MaBanque Pro"

    def __init__(self, titulaire, solde_initial=0):
        if solde_initial < 0:
            raise ErreurBanque("Le solde initial ne peut pas être négatif.")
        self.titulaire = titulaire
        self._solde = float(solde_initial)
        self.tentatives_echouees = 0

    @property
    def solde(self):
        return self._solde

    def deposer(self, montant):
        if not isinstance(montant, (int, float)) or montant <= 0:
            raise ErreurBanque("Le montant doit être un nombre positif.")
        self._solde += montant

    def retirer(self, montant):
        if not isinstance(montant, (int, float)) or montant <= 0:
            raise ErreurBanque("Le montant doit être un nombre positif.")
        if montant > self._solde:
            self.tentatives_echouees += 1
            raise ErreurBanque(f"Fonds insuffisants. Disponible : {self._solde} €")
        self._solde -= montant