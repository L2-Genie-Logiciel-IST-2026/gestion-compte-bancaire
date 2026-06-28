# main.py
from compte import CompteBancaire
from operations import afficher_infos


def main():
    # Instanciation de l'objet
    mon_compte = CompteBancaire("Jean", 100)

    while True:
        afficher_infos(mon_compte)
        print("1. Déposer | 2. Retirer | 3. Quitter")
        choix = input("Votre choix : ")

        if choix == "1":
            try:
                mt = float(input("Montant à déposer : "))
                if mon_compte.deposer(mt):
                    print("Dépôt réussi.")
            except ValueError:
                print("Erreur : Veuillez entrer un nombre.")

        elif choix == "2":
            try:
                mt = float(input("Montant à retirer : "))
                if not mon_compte.retirer(mt):
                    print("Erreur : Solde insuffisant.")
            except ValueError:
                print("Erreur : Veuillez entrer un nombre.")

        elif choix == "3":
            print("Au revoir !")
            break


if __name__ == "__main__":
    main()