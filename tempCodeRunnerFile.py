for nom, ligne in zip(noms_ext, tableau_final):
    # Formater chaque valeur avec 2 décimales
    valeurs_formatees = [f"{val:>8.2f}" for val in ligne]
    print(f"{nom:<20} | {' | '.join(valeurs_formatees)} |")

print(separateur_inter)