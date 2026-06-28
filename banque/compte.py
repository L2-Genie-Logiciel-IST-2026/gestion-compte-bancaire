class CompteBancaire:
    # Attribut de classe (partagé par tous les comptes)
    banque_nom = "MaBanque Pro"

    def __init__(self, titulaire, solde_initial=0):
        # Attributs d'instance
        self.titulaire = titulaire
        self._solde = solde_initial  # Le '_' indique un accès protégé
        self.tentatives_echouees = 0

    @property
    def solde(self):
        return self._solde

    def deposer(self, montant):
        if montant > 0:
            self._solde += montant
            return True
        return False

    def retirer(self, montant):
        if 0 < montant <= self._solde:
            self._solde -= montant
            return True
        else:
            self.tentatives_echouees += 1
            return False