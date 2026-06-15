import os

# ============================================================================
# 1. DESIGN DES DONNÉES : Initialisation du tableau d'enregistrements (Records)
# ============================================================================
# Chaque élément est un dictionnaire (Record) représentant un médicament.
# Le tableau (Array) regroupe exactement vos 5 données de test.
STOCK_FILE = "stock_pharmacie.txt"
TMP_STOCK_FILE = "stock_pharmacie.tmp"


def initialiser_stock():
    return [
        {"id": 101, "nom": "Paracetamol", "quantite": 50, "prix": 500},
        {"id": 102, "nom": "Amoxicilline", "quantite": 12, "prix": 2500},
        {"id": 103, "nom": "Artesunate", "quantite": 25, "prix": 1800},
        {"id": 104, "nom": "Ibuprofene", "quantite": 8, "prix": 900},
        {"id": 105, "nom": "Vitamine C", "quantite": 30, "prix": 400}
    ]


def charger_stock():
    """Charge le stock depuis un fichier texte, sinon retourne le stock initial."""
    stock_initial = initialiser_stock()

    if not os.path.exists(STOCK_FILE):
        try:
            with open(STOCK_FILE, "a", encoding="utf-8"):
                pass
        except Exception as e:
            print(f"⚠️ Impossible de créer {STOCK_FILE} : {e}")
        return stock_initial

    try:
        with open(STOCK_FILE, "r", encoding="utf-8") as f:
            stock = []
            for numero, ligne in enumerate(f, start=1):
                ligne = ligne.strip()
                if not ligne:
                    continue
                parts = ligne.split(";")
                if len(parts) != 4:
                    print(f"⚠️ Ligne {numero} invalide ignorée dans {STOCK_FILE} : {ligne}")
                    continue
                try:
                    produit_id = int(parts[0])
                    quantite = int(parts[2])
                    prix = int(parts[3])
                except ValueError:
                    print(f"⚠️ Valeur invalide ignorée dans {STOCK_FILE} à la ligne {numero} : {ligne}")
                    continue
                nom = parts[1]
                stock.append({"id": produit_id, "nom": nom, "quantite": quantite, "prix": prix})
            if stock:
                return stock
    except Exception as e:
        print(f"⚠️ Erreur lors du chargement du fichier de stock : {e}")

    return stock_initial


def sauvegarder_stock(stock):
    """Écrit le stock dans un fichier texte de façon sûre."""
    try:
        with open(TMP_STOCK_FILE, "w", encoding="utf-8") as f:
            for produit in stock:
                f.write(f"{produit['id']};{produit['nom']};{produit['quantite']};{produit['prix']}\n")
        os.replace(TMP_STOCK_FILE, STOCK_FILE)
    except Exception as e:
        print(f"⚠️ Erreur lors de la sauvegarde du stock : {e}")
        try:
            if os.path.exists(TMP_STOCK_FILE):
                os.remove(TMP_STOCK_FILE)
        except Exception:
            pass


stock_pharmacie = charger_stock()


# ==============================================================================
# 2. FONCTIONS DE GESTION (Tâche unique, Boucles et Conditions)
# ==============================================================================

def vendre_medicament(tableau, nom_recherche, quantite_demandee):
    """
    Tâche : Gérer la vente d'un médicament en mettant à jour son stock.
    Contrôle de flux : Utilise une boucle 'for' et des conditions 'if/else'.
    """
    for produit in tableau:
        # .lower() permet de ne pas être bloqué par les majuscules/minuscules
        if produit["nom"].lower() == nom_recherche.lower():
            # Condition de vérification du stock disponible
            if produit["quantite"] >= quantite_demandee:
                produit["quantite"] -= quantite_demandee
                print(f"✅ VENTE RÉUSSIE : {quantite_demandee} boite(s) de {produit['nom']} vendue(s).")
                print(f"   Nouveau stock pour ce produit : {produit['quantite']}")
                sauvegarder_stock(tableau)
                return
            else:
                print(f"❌ Stock insuffisant pour {produit['nom']} : il reste {produit['quantite']} boîte(s).")
                return

    print(f"⚠️ ERREUR : Le médicament '{nom_recherche}' n'existe pas en pharmacie.")


def calculer_valeur_totale(tableau):
    """
    Tâche : Calculer et afficher la valeur financière totale du stock.
    Contrôle de flux : Boucle 'for' pour accumuler les prix.
    """
    total_general = 0
    print("\n--- ÉTAT FINANCIER DU STOCK ---")
    for produit in tableau:
        valeur_produit = produit["quantite"] * produit["prix"]
        print(f"• {produit['nom']} : {produit['quantite']} boîtes x {produit['prix']:,} FCFA = {valeur_produit:,} FCFA")
        total_general += valeur_produit
    print(f"👉 Valeur totale du stock de la pharmacie : {total_general:,} FCFA\n")


# ==============================================================================
# 3. FONCTION DE RECHERCHE LINÉAIRE (Exigence n°4)
# ==============================================================================
def chercher_medicament_lineaire(tableau, recherche):
    """
    Tâche : Rechercher un médicament par son nom ou son ID.
    """
    try:
        identifiant = int(recherche)
    except ValueError:
        identifiant = None

    for produit in tableau:
        if identifiant is not None and produit["id"] == identifiant:
            return produit
        if produit["nom"].lower() == recherche.lower():
            return produit  # Retourne l'enregistrement complet s'il est trouvé
    return None  # Retourne None si le produit n'existe pas


# ==============================================================================
# 4. FONCTION DE TRI À BULLES (Exigence n°5)
# ==============================================================================
def tri_a_bulles_quantite(tableau):
    """
    Tâche : Trier le tableau en place par quantité croissante.
    Contrôle de flux : Deux boucles imbriquées et une condition de permutation.
    """
    n = len(tableau)
    # Boucle externe pour répéter les passages
    for i in range(n):
        # Boucle interne pour comparer les éléments adjacents
        for j in range(0, n - i - 1):
            # Condition : Si l'élément actuel est plus grand que le suivant, on permute
            if tableau[j]["quantite"] > tableau[j + 1]["quantite"]:
                # Syntaxe Python pour permuter deux variables proprement : (A, B = B, A)
                tableau[j], tableau[j + 1] = tableau[j + 1], tableau[j]


# ==============================================================================
# 5. FONCTION POUR AFFICHER LES MÉDICAMENTS DISPONIBLES
# ==============================================================================
def afficher_medicaments(tableau):
    """Affiche la liste de tous les médicaments disponibles"""
    print("\n--- MÉDICAMENTS DISPONIBLES ---")
    for i, produit in enumerate(tableau, 1):
        print(f"{i}. {produit['nom']:<15} | ID: {produit['id']} | Stock: {produit['quantite']} | Prix: {produit['prix']} FCFA")


# ===============================================================================
# 6. FONCTIONS D'AJOUT ET DE SUPPRESSION
# ===============================================================================
def ajouter_medicament(tableau):
    """Ajoute un nouveau médicament au stock après saisie utilisateur."""
    try:
        id_str = input("Entrez l'ID du produit (nombre) : ").strip()
        produit_id = int(id_str)
    except ValueError:
        print("❌ ID invalide. Opération annulée.")
        return

    nom = input("Entrez le nom du médicament : ").strip()
    if not nom:
        print("❌ Nom vide. Opération annulée.")
        return

    # Vérifier l'unicité de l'ID ou du nom
    for p in tableau:
        if p["id"] == produit_id or p["nom"].lower() == nom.lower():
            print("❌ Un produit avec ce nom ou cet ID existe déjà.")
            return

    try:
        quantite = int(input("Quantité initiale : ").strip())
        prix = int(input("Prix unitaire (FCFA) : ").strip())
    except ValueError:
        print("❌ Quantité ou prix invalide. Opération annulée.")
        return

    tableau.append({"id": produit_id, "nom": nom, "quantite": quantite, "prix": prix})
    sauvegarder_stock(tableau)
    print(f"✅ Produit '{nom}' ajouté avec succès.")


def supprimer_medicament(tableau):
    """Supprime un médicament du stock en fonction du nom ou de l'ID."""
    if not tableau:
        print("⚠️ Le stock est vide.")
        return

    afficher_medicaments(tableau)
    cle = input("Entrez le nom ou l'ID du produit à supprimer : ").strip()

    # essayer par ID d'abord
    cible = None
    try:
        id_cible = int(cle)
        for p in tableau:
            if p["id"] == id_cible:
                cible = p
                break
    except ValueError:
        # pas un entier, chercher par nom
        for p in tableau:
            if p["nom"].lower() == cle.lower():
                cible = p
                break

    if cible:
        tableau.remove(cible)
        sauvegarder_stock(tableau)
        print(f"✅ Produit '{cible['nom']}' (ID: {cible['id']}) supprimé.")
    else:
        print("❌ Produit non trouvé. Aucune suppression effectuée.")


# ===============================================================================
# 7. MENU INTERACTIF POUR SIMULER LES VENTES (mis à jour)
# ===============================================================================
def menu_simulation():
    """Menu interactif pour tester les ventes et les opérations"""
    while True:
        print("\n" + "="*50)
        print("📦 SYSTÈME DE GESTION DE PHARMACIE")
        print("="*50)
        print("1️⃣  - Vendre un médicament")
        print("2️⃣  - Afficher le stock actuel")
        print("3️⃣  - Rechercher un médicament")
        print("4️⃣  - Voir la valeur totale du stock")
        print("5️⃣  - Trier le stock par quantité")
        print("6️⃣  - Réinitialiser le stock")
        print("7️⃣  - Ajouter un produit")
        print("8️⃣  - Supprimer un produit")
        print("9️⃣  - Enregistrer et quitter")
        print("0️⃣  - Quitter")
        print("="*50)
        
        choix = input("Choisissez une option (0-8) : ").strip()
        
        if choix == "1":
            # Vendre un médicament
            afficher_medicaments(stock_pharmacie)
            nom = input("\n🔍 Entrez le nom du médicament à vendre : ").strip()
            try:
                quantite = int(input("📊 Quantité à vendre : "))
                if quantite > 0:
                    vendre_medicament(stock_pharmacie, nom, quantite)
                else:
                    print("❌ La quantité doit être positive !")
            except ValueError:
                print("❌ Veuillez entrer un nombre valide !")
        
        elif choix == "2":
            # Afficher le stock
            print("\n=== ÉTAT ACTUEL DU STOCK ===")
            for p in stock_pharmacie:
                print(f"ID: {p['id']} | {p['nom']:<15} | Quantité: {p['quantite']:<3} | Prix: {p['prix']} FCFA")
        
        elif choix == "3":
            # Rechercher un médicament
            afficher_medicaments(stock_pharmacie)
            recherche = input("\n🔍 Entrez le nom ou l'ID du médicament à chercher : ").strip()
            resultat = chercher_medicament_lineaire(stock_pharmacie, recherche)
            if resultat:
                print(f"✅ Trouvé ! Détails : {resultat}")
            else:
                print(f"❌ Le médicament '{recherche}' n'existe pas.")
        
        elif choix == "4":
            # Valeur totale du stock
            calculer_valeur_totale(stock_pharmacie)
        
        elif choix == "5":
            # Trier par quantité
            print("🔄 Tri en cours...")
            tri_a_bulles_quantite(stock_pharmacie)
            print("\n=== STOCK TRIÉ PAR QUANTITÉ (CROISSANTE) ===")
            for p in stock_pharmacie:
                print(f"ID: {p['id']} | {p['nom']:<15} | Quantité: {p['quantite']:<3} | Prix: {p['prix']} FCFA")
        
        elif choix == "6":
            # Réinitialiser le stock
            confirmation = input("⚠️  Êtes-vous sûr de vouloir réinitialiser ? (oui/non) : ").lower()
            if confirmation == "oui":
                stock_pharmacie.clear()
                stock_pharmacie.extend([
                    {"id": 101, "nom": "Paracetamol", "quantite": 50, "prix": 500},
                    {"id": 102, "nom": "Amoxicilline", "quantite": 12, "prix": 2500},
                    {"id": 103, "nom": "Artesunate", "quantite": 25, "prix": 1800},
                    {"id": 104, "nom": "Ibuprofene", "quantite": 8, "prix": 900},
                    {"id": 105, "nom": "Vitamine C", "quantite": 30, "prix": 400}
                ])
                sauvegarder_stock(stock_pharmacie)
                print("✅ Stock réinitialisé et sauvegardé !")
        
        elif choix == "7":
            # Ajouter un produit
            ajouter_medicament(stock_pharmacie)
        
        elif choix == "8":
            # Supprimer un produit
            supprimer_medicament(stock_pharmacie)
        
        elif choix == "9":
            # Enregistrer et quitter
            sauvegarder_stock(stock_pharmacie)
            print("✅ Stock sauvegardé. Fermeture du programme...")
            break
        
        elif choix == "0":
            print("\n👋 Au revoir ! Fermeture du programme...")
            break
        
        else:
            print("❌ Option invalide ! Veuillez choisir entre 0 et 9.")


# ==============================================================================
# 7. DEMONSTRATION / SCRIPT DE TEST
# ==============================================================================
if __name__ == "__main__":
    print("🎯 Bienvenue dans le simulateur de ventes de pharmacie !")
    menu_simulation()