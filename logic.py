# logic.py

def deposer(compte, montant):
    if montant > 0:
        compte["solde"] += montant
        return True, "Dépôt effectué avec succès."
    return False, "Montant invalide."

def retirer(compte, montant):
    if montant > compte["solde"]:
        compte["tentatives"] += 1
        return False, "Solde insuffisant."
    compte["solde"] -= montant
    return True, "Retrait effectué."