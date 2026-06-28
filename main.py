# --- VARIABLES GLOBALES (Mauvaise pratique !) ---
solde = 100
nom_utilisateur = "Jean"
compte_bloque = False
tentatives = 0


# --- FONCTIONS NON STRUCTUREES ---

def afficher_menu():
    print("--- BANQUE ---")
    print("1. Voir solde")
    print("2. Deposer")
    print("3. Retirer")


def voir_solde():
    # Accès direct à la globale
    global solde
    print("Votre solde est de : " + str(solde) + " euros.")


def deposer_argent():
    global solde
    montant = input("Combien voulez-vous deposer ? ")
    # Pas de vérification si montant est un nombre
    solde = solde + int(montant)
    print("Depot effectue.")
    print("Votre nouveau solde est de : " + str(solde))


def retirer_argent():
    global solde, tentatives
    montant = input("Combien voulez-vous retirer ? ")

    # Gestion d'état problématique
    if int(montant) > solde:
        print("Erreur : Solde insuffisant.")
        tentatives = tentatives + 1
    else:
        solde = solde - int(montant)
        print("Retrait effectue.")
        print("Il reste : " + str(solde))


# --- LOGIQUE PRINCIPALE ---

print("Bienvenue " + nom_utilisateur)

# Redondance : on répète la logique au lieu d'utiliser une boucle propre
afficher_menu()
choix = input("Votre choix : ")

if choix == "1":
    voir_solde()
elif choix == "2":
    deposer_argent()
elif choix == "3":
    retirer_argent()
else:
    print("Choix invalide")

# On redemande une fois pour montrer la répétition inutile
afficher_menu()
choix = input("Votre choix : ")

if choix == "1":
    voir_solde()
elif choix == "2":
    deposer_argent()
elif choix == "3":
    retirer_argent()
else:
    print("Choix invalide")

