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
tasks = []

while True:
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        titre = input("Titre de la tâche : ")
        tasks.append(titre)
        print("Tâche ajoutée.")

    elif choix == "2":
        if len(tasks) == 0:
            print("Aucune tâche enregistrée.")
        else:
            print("\nListe des tâches :")
            for i, tache in enumerate(tasks, start=1):
                print(f"{i}. {tache}")

    elif choix == "0":
        print("Au revoir !")
        break

    else:
        print("Choix invalide.")