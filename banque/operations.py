# banque/operations.py

def afficher_infos(compte):
    print(f"\n--- {compte.banque_nom} ---")
    print(f"Propriétaire : {compte.titulaire} | Solde : {compte.solde} €")