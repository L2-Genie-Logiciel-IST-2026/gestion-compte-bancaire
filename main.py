# main.py
import data
import logic


def afficher_menu():
    print(f"\n--- BANQUE DE {data.compte['proprietaire']} ---")
    print(f"Solde actuel : {data.compte['solde']} €")
    print("1. Déposer")
    print("2. Retirer")
    print("3. Quitter")


def run():
    while True:
        afficher_menu()
        choix = input("Choisissez une option : ")

        if choix == "1":
            montant = float(input("Montant à déposer : "))
            succes, message = logic.deposer(data.compte, montant)
            print(message)

        elif choix == "2":
            montant = float(input("Montant à retirer : "))
            succes, message = logic.retirer(data.compte, montant)
            print(message)

        elif choix == "3":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")

if __name__ == "__main__":
    run()