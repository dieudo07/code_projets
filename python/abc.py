classe= [
    {"nom": "Alice", "note": 15},
    {"nom": "Bob", "note": 12},
    {"nom": "Charlie", "note": 18}
]
def calculer_moyenne(liste_eleves):
    total_notes = 0
    for eleve in liste_eleves:
        total_notes += eleve["note"]
    moyenne = total_notes / len(liste_eleves)
    return moyenne
resultat = calculer_moyenne(classe)
print(f"la moyenne de le classe est: {resultat}/20")