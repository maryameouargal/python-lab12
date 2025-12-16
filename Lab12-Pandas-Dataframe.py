
# ETAPE 1
#Task 1.1 – Initialisation de l’environnement
import numpy as np

#Task 1.2 – Définir le mini-jeu de données
print("Étape 1 - Mise en place du dataset")
noms = np.array(["Alice", "Bob", "Chloé", "David"])

notes = np.array([[14.5, 16.0, 13.0], [11.0, 10.5, 12.5],[17.0, 18.5, 16.5],  [9.0, 11.0, 10.0] ])

print("\nÉtudiants:", noms)
print("\nNotes:",notes)

# Task 1.3 -Vérifiez les shapes 
print("\nShape of 'noms' array:", noms.shape)
print("Shape of 'notes' matrix:", notes.shape)

# ETAPE 2
print("Étape 2 – Statistiques globales")

# Task 2.1 – Moyenne, minimum, maximum, somme, écart-type (global)
moyenne_globale = np.mean(notes)
min_global = np.min(notes)
max_global = np.max(notes)
somme_globale = np.sum(notes)
ecart_type_global = np.std(notes)

print("\nTask 2.1 – Moyenne, minimum, maximum, somme, écart-type (global)")
print(f"Moyenne générale : {moyenne_globale:.2f}")
print(f"Minimum global : {min_global}")
print(f"Maximum global : {max_global}")
print(f"Somme globale : {somme_globale}")
print(f"Écart-type global : {ecart_type_global:.2f}")

# ETAPE 3
print("Étape 3: Statistiques par axe (ligne & colonne)")

# Task 3.1 – Axe 0 (par épreuve)
moyennes_epreuves = np.mean(notes, axis=0)
mins_epreuves = np.min(notes, axis=0)
maxs_epreuves = np.max(notes, axis=0)
std_epreuves = np.std(notes, axis=0)

print("\n-Task 3.1 – Axe 0 (par épreuve)")
print("Moyennes par épreuve :", moyennes_epreuves)
print("Min par épreuve :", mins_epreuves)
print("Max par épreuve :", maxs_epreuves)
print("Écart-type par épreuve :", std_epreuves)

# Task 3.2 – Axe 1 (par étudiant)
moyennes_etudiants = np.mean(notes, axis=1)
mins_etudiants = np.min(notes, axis=1)
maxs_etudiants = np.max(notes, axis=1)
std_etudiants = np.std(notes, axis=1)

print("\n-Task 3.2 – Axe 1 (par étudiant)")
print("Moyenne personnelle :", moyennes_etudiants)
print("Note min. personnelle :", mins_etudiants)
print("Note max. personnelle :", maxs_etudiants)
print("Dispersion personnelle :", std_etudiants)

# ETAPE 4
print("\nÉtape 4 – Identification de performances")
 
 #Task 4.1 – Étudiant avec la meilleure moyenne
idx_top_etudiant = np.argmax(moyennes_etudiants)
meilleur_etudiant = noms[idx_top_etudiant]
meilleure_moyenne = moyennes_etudiants[idx_top_etudiant]

print(" Task 4.1 - Meilleur étudiant ")
print(f"Indice du meilleur étudiant: {idx_top_etudiant}")
print(f"Top étudiant : {meilleur_etudiant} ({meilleure_moyenne:.2f})")

# Task 4.2 – Épreuve la plus difficile
epreuves = np.array(['E1', 'E2', 'E3']) 
idx_epreuve_difficile = np.argmin(moyennes_epreuves)
epreuve_difficile = epreuves[idx_epreuve_difficile]
moyenne_epreuve_difficile = moyennes_epreuves[idx_epreuve_difficile]

print("\n Task 4.2 - Épreuve la plus difficile ")
print(f"Épreuve la plus difficile : {epreuve_difficile} (moy. {moyenne_epreuve_difficile:.2f})")

# ETAPE 5
print("\nÉtape 5: Sélection conditionnelle (filtres)")

# Task 5.1 – Étudiants dépassant un seuil (moyenne ≥ 12)
print("\nTask 5.1 - Étudiants avec moyenne ≥ 12")

seuil_moyenne = 12
masque_moyenne = moyennes_etudiants >= seuil_moyenne
etudiants_admis = noms[masque_moyenne]
notes_admis = notes[masque_moyenne]

print(f"Seuil de moyenne: {seuil_moyenne}")
print(f"Étudiants avec moyenne ≥ {seuil_moyenne} : {etudiants_admis}")
print("Leurs notes :")
print(notes_admis)
print(f"Moyennes correspondantes: {moyennes_etudiants[masque_moyenne]}")

# Task 5.2 – Filtrer selon une colonne (ex. note ≥ 15 à l'épreuve E2)
print("\n Task 5.2 - Étudiants avec ≥15 en E2 ")

masque_e2 = notes[:, 1] >= 15  
print(f"Notes en E2 (colonne 1): {notes[:, 1]}")
print(f"Étudiants avec ≥15 en E2 : {noms[masque_e2]}")
print(f"Leurs notes en E2: {notes[masque_e2, 1]}")

# ETAPE 6
print("Étape 6: Enrichissement & reconstitution d'un tableau final")

# Task 6.1 – Calculer les moyennes en colonne (ajout à droite)
print("\nTask 6.1 - Ajout des moyennes comme colonne ")
moyennes_colonne = moyennes_etudiants.reshape(-1, 1)
notes_enrichies = np.hstack([notes, moyennes_colonne])
print("\nNotes + moyenne individuelle :")
print(notes_enrichies)

# Ajouter un nom d'épreuve pour cette nouvelle colonne
epreuves_ext = np.append(epreuves, "Moyenne")
print(f"\nColonnes : {epreuves_ext}")

# Task 6.2 – Ajouter une ligne de statistique (moyennes par épreuve)
print("\n Task 6.2 - Ajout d'une ligne de moyennes globales ")
ligne_moyennes = np.append(moyennes_epreuves, [np.mean(moyennes_etudiants)])
tableau_final = np.vstack([notes_enrichies, ligne_moyennes])
noms_ext = np.append(noms, "Moyennes globales")

print("Tableau final :\n", tableau_final)
print("Lignes :", noms_ext)

# Task 6.3 – (Optionnel) Ajouter d'autres métriques
print("\nTask 6.3 - Ajout de l'écart-type comme colonne ")

# Convertir std_etudiants en colonne
ecarts_colonne = std_etudiants.reshape(-1, 1)

# Ajouter cette colonne au tableau enrichi
notes_info = np.hstack([notes_enrichies, ecarts_colonne])

# Ajouter "Écart-type" aux noms des colonnes
epreuves_finales = np.append(epreuves_ext, "Écart-type")

print("Tableau avec écart-type :")
print(notes_info)
print(f"\nColonnes finales : {epreuves_finales}")

# ETAPE 7
print("Étape 7: Synthèse visuelle / Rapport (optionnel)")
print("\nRapport formaté des résultats ")

# Créer un séparateur visuel
separateur = "=" * 80
separateur_inter = "-" * 80

print(separateur)
print("RAPPORT D'ANALYSE DES PERFORMANCES ÉTUDIANTES".center(80))
print(separateur)

print("\nTABLEAU DES RÉSULTATS :")
print(separateur_inter)
print(f"{'Étudiant':<20} | {'E1':>8} | {'E2':>8} | {'E3':>8} | {'Moyenne':>8} |")
print(separateur_inter)

for nom, ligne in zip(noms_ext, tableau_final):
    # Formater chaque valeur avec 2 décimales
    valeurs_formatees = [f"{val:>8.2f}" for val in ligne]
    print(f"{nom:<20} | {' | '.join(valeurs_formatees)} |")

print(separateur_inter)