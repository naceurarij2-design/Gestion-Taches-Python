tasks = []

while True:
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        titre = input("Titre de la tâche : ")
        tasks.append(titre)
        print("Tâche ajoutée.")

    elif choix == "0":
        print("Au revoir !")
        break

    else:
        print("Choix invalide.")