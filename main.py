# main.py
from banque import CompteBancaire, ErreurBanque, afficher_infos


def main():
    try:
        mon_compte = CompteBancaire("Jean", 100)
    except ErreurBanque as e:
        print(f"Erreur fatale : {e}")
        return

    while True:
        afficher_infos(mon_compte)
        print("1. Déposer | 2. Retirer | 3. Quitter")
        choix = input("Votre choix : ")

        if choix in ["1", "2"]:
            try:
                montant = float(input("Montant : "))
                if choix == "1":
                    mon_compte.deposer(montant)
                else:
                    mon_compte.retirer(montant)
                print("Opération réussie.")
            except ValueError:
                print("Erreur : Veuillez entrer une valeur numérique.")
            except ErreurBanque as e:
                print(f"Erreur métier : {e}")

        elif choix == "3":
            print("Au revoir.")
            break


if __name__ == "__main__":
    main()