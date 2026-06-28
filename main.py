from banque import CompteBancaire, afficher_infos


def main():
    # Création d'un objet
    mon_compte = CompteBancaire("Jean", 100)

    while True:
        afficher_infos(mon_compte)
        print("1. Déposer | 2. Retirer | 3. Quitter")
        choix = input("Votre choix : ")

        if choix == "1":
            mt = float(input("Montant : "))
            if mon_compte.deposer(mt):
                print("Succès.")
        elif choix == "2":
            mt = float(input("Montant : "))
            if not mon_compte.retirer(mt):
                print("Erreur : Solde ou montant invalide.")
        elif choix == "3":
            break


if __name__ == "__main__":
    main()