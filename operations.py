# operations.py

def afficher_infos(compte):
    print(f"\n--- {compte.banque_nom} ---")
    print(f"Propriétaire : {compte.titulaire}")
    print(f"Solde : {compte.solde} €")