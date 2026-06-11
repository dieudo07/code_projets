# ==============================================================================
# 1. DESIGN DES DONNÉES : Initialisation du tableau d'enregistrements (Records)
# ==============================================================================
# Chaque élément est un dictionnaire (Record) représentant un employé.
# Le tableau (Array) regroupe exactement 5 employés pour les données de test.
personnel_entreprise = [
    {"id": 201, "nom": "Traore Alizeta", "retards": 3, "salaire_base": 250000},
    {"id": 202, "nom": "Ouedraogo Issa", "retards": 0, "salaire_base": 180000},
    {"id": 203, "nom": "Kabore Moussa", "retards": 5, "salaire_base": 300000},
    {"id": 204, "nom": "Zongo Aminata", "retards": 1, "salaire_base": 150000},
    {"id": 205, "nom": "Diallo Boureima", "retards": 2, "salaire_base": 400000}
]

# Règle de l'entreprise : chaque retard retire 2% (0.02) du salaire brut
TAUX_PENALITE_PAR_RETARD = 0.02


# ==============================================================================
# 2. FONCTIONS DE GESTION (Tâche unique, Boucles et Conditions)
# ==============================================================================

def pointer_presence(tableau, id_recherche, est_en_retard):
    """
    Tâche unique : Enregistrer le pointage d'un employé le matin via son ID (empreinte).
    Contrôle de flux : Utilise une boucle 'for' et des conditions 'if/else'.
    """
    for employe in tableau:
        if employe["id"] == id_recherche:
            if est_en_retard: # Équivalent à est_en_retard == True
                employe["retards"] += 1
                print(f"⚠️ POINTAGE RETARD : {employe['nom']} est arrivé(e) en retard.")
                print(f"   Nouveau total de retards ce mois-ci : {employe['retards']}")
            else:
                print(f"✅ POINTAGE À L'HEURE : {employe['nom']} est à son poste.")
            return # On quitte la fonction dès que l'employé est trouvé
            
    print(f"❌ ERREUR : Empreinte digitale (ID {id_recherche}) non reconnue dans le système.")


def generer_fiche_paie(tableau):
    """
    Tâche unique : Calculer et afficher les fiches de paie avec les pénalités.
    Contrôle de flux : Boucle 'for' pour le traitement et conditions pour le calcul.
    """
    print("\n" + "="*60)
    print("      CALCUL DES SALAIRES DU MOIS (APRÈS PÉNALITÉS)")
    print("="*60)
    
    for employe in tableau:
        # Calcul du pourcentage de réduction cumulé
        pourcentage_coupe = employe["retards"] * TAXU_PENALITE_PAR_RETARD if 'TAXU_PENALITE_PAR_RETARD' in globals() else employe["retards"] * TAUX_PENALITE_PAR_RETARD
        
        # Structure conditionnelle pour appliquer ou non la retenue sur salaire
        if pourcentage_coupe > 0:
            montant_penalite = employe["salaire_base"] * pourcentage_coupe
            salaire_net = employe["salaire_base"] - montant_penalite
            
            print(f"• {employe['nom']:<16} | Retards: {employe['retards']} | "
                  f"Pénalité: -{montant_penalite:>5.0f} FCFA ({pourcentage_coupe*100:>2.0f}%) | "
                  f"Net à payer: {salaire_net:>6.0f} FCFA")
        else:
            print(f"• {employe['nom']:<16} | Retards: 0 | "
                  f"Pénalité: Aucun      ( 0%) | "
                  f"Net à payer: {employe['salaire_base']:>6.0f} FCFA")
    print("="*60 + "\n")


# ==============================================================================
# 3. FONCTION DE RECHERCHE LINÉAIRE (Exigence n°4)
# ==============================================================================
def chercher_employe_lineaire(tableau, nom_recherche):
    """
    Tâche unique : Rechercher un employé dans le tableau en utilisant son nom (Clé).
    Parcours : Séquentiel (case par case).
    """
    for employe in tableau:
        # .lower() permet d'ignorer les différences de majuscules/minuscules
        if employe["nom"].lower() == nom_recherche.lower():
            return employe # Retourne l'enregistrement complet de l'employé trouvé
    return None # Retourne None si le nom n'existe pas


# ==============================================================================
# 4. FONCTION DE TRI À BULLES (Exigence n°5)
# ==============================================================================
def tri_a_bulles_retards(tableau):
    """
    Tâche unique : Trier le personnel par ordre croissant du nombre de retards.
    Contrôle de flux : Deux boucles imbriquées et une structure de permutation.
    """
    n = len(tableau)
    # Boucle externe pour effectuer les passages successifs
    for i in range(n):
        # Boucle interne pour comparer les éléments adjacents
        for j in range(0, n - i - 1):
            # Condition : Si l'élément actuel a plus de retards que le suivant, on échange
            if tableau[j]["retards"] > tableau[j + 1]["retards"]:
                # Syntaxe Python pour permuter instantanément deux enregistrements
                tableau[j], tableau[j + 1] = tableau[j + 1], tableau[j]


# ==============================================================================
# 5. SCRIPT DE TEST / DÉMONSTRATION EN CONSOLE
# ==============================================================================
def chercher_employe_par_id(tableau, id_recherche):
    """
    Recherche d'un employé par son ID.
    """
    for employe in tableau:
        if employe["id"] == id_recherche:
            return employe
    return None


def menu_interactif():
    """Menu interactif pour consulter et gérer le personnel."""
    while True:
        print("\n" + "="*50)
        print("👥 GESTION DU PERSONNEL - MENU INTERACTIF")
        print("="*50)
        print("1 - Afficher tout le personnel")
        print("2 - Rechercher un employé par nom")
        print("3 - Rechercher un employé par ID")
        print("4 - Enregistrer pointage (présence / retard)")
        print("5 - Générer fiches de paie")
        print("6 - Trier par retards (croissant)")
        print("0 - Quitter")
        print("="*50)

        choix = input("Choisissez une option (0-6) : ").strip()

        if choix == "1":
            print("\n--- LISTE DU PERSONNEL ---")
            for emp in personnel_entreprise:
                print(f"ID: {emp['id']} | Nom: {emp['nom']:<20} | Retards: {emp['retards']} | Salaire Base: {emp['salaire_base']} FCFA")

        elif choix == "2":
            nom = input("Entrez le nom complet de l'employé : ").strip()
            if not nom:
                print("❌ Nom vide.")
                continue
            res = chercher_employe_lineaire(personnel_entreprise, nom)
            if res:
                print(f"✅ Trouvé : ID {res['id']} | Nom: {res['nom']} | Retards: {res['retards']} | Salaire Base: {res['salaire_base']} FCFA")
            else:
                print("❌ Employé introuvable.")

        elif choix == "3":
            try:
                id_search = int(input("Entrez l'ID de l'employé : ").strip())
            except ValueError:
                print("❌ ID invalide.")
                continue
            res = chercher_employe_par_id(personnel_entreprise, id_search)
            if res:
                print(f"✅ Trouvé : ID {res['id']} | Nom: {res['nom']} | Retards: {res['retards']} | Salaire Base: {res['salaire_base']} FCFA")
            else:
                print("❌ Employé introuvable.")

        elif choix == "4":
            try:
                id_pt = int(input("Entrez l'ID pour le pointage : ").strip())
            except ValueError:
                print("❌ ID invalide.")
                continue
            rep = input("L'employé est-il en retard ? (oui/non) : ").strip().lower()
            est_retard = True if rep == 'oui' else False
            pointer_presence(personnel_entreprise, id_pt, est_en_retard=est_retard)

        elif choix == "5":
            generer_fiche_paie(personnel_entreprise)

        elif choix == "6":
            tri_a_bulles_retards(personnel_entreprise)
            print("✅ Tri effectué.")

        elif choix == "0":
            print("Au revoir !")
            break

        else:
            print("❌ Option invalide. Choisissez entre 0 et 6.")


if __name__ == "__main__":
    menu_interactif()