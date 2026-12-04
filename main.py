tasks = []

def ajouter_tache():
    titre = input("Titre de la tâche : ")
    tasks.append({
        "titre": titre,
        "terminee": False
    })
    print("Tâche ajoutée.")

def afficher_taches():
    if not tasks:
        print("Aucune tâche.")
        return

    for i, task in enumerate(tasks, start=1):
        statut = "✓" if task["terminee"] else "✗"
        print(f"{i}. {task['titre']} [{statut}]")

def rechercher_tache():
    mot = input("Mot-clé : ").lower()

    trouve = False

    for task in tasks:
        if mot in task["titre"].lower():
            print(task["titre"])
            trouve = True

    if not trouve:
        print("Aucune tâche trouvée.")

def modifier_tache():
    afficher_taches()

    numero = int(input("Numéro de la tâche : ")) - 1

    if 0 <= numero < len(tasks):
        nouveau_titre = input("Nouveau titre : ")
        tasks[numero]["titre"] = nouveau_titre
        print("Tâche modifiée.")
    else:
        print("Numéro invalide.")

    afficher_taches()

    index = int(input("Numéro de la tâche à modifier : ")) - 1

    if 0 <= index < len(tasks):
        nouveau_titre = input("Nouveau titre : ")
        tasks[index]["titre"] = nouveau_titre
        print("Tâche modifiée.")
    else:
        print("Numéro invalide.")

def supprimer_tache():
    if not tasks:
        print("Aucune tâche disponible.")
        return

    afficher_taches()

    index = int(input("Numéro de la tâche à supprimer : ")) - 1

    if 0 <= index < len(tasks):
        tasks.pop(index)
        print("Tâche supprimée.")
    else:
        print("Numéro invalide.")

def marquer_terminee():
    if not tasks:
        print("Aucune tâche disponible.")
        return

    afficher_taches()

    index = int(input("Numéro de la tâche terminée : ")) - 1

    if 0 <= index < len(tasks):
        tasks[index]["terminee"] = True
        print("Tâche marquée comme terminée.")
    else:
        print("Numéro invalide.")

while True:

    print("\n===== MENU =====")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer comme terminée")
    print("7. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_tache()

    elif choix == "2":
        afficher_taches()

    elif choix == "3":
        rechercher_tache()

    elif choix == "4":
        modifier_tache()

    elif choix == "5":
        supprimer_tache()

    elif choix == "6":
        marquer_terminee()

    elif choix == "7":
        print("Fin du programme.")
        break

    else:
        print("Choix invalide.")