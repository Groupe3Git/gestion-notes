"""Ligne de commande : python -m gestion_notes donnees/exemple.csv"""
import argparse
import sys

from .classement import classer
from .export import exporter_csv, exporter_json
from .lecture import lire_csv
from .notes import admis, mention, moyenne
from .stats import ecart, mediane


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="gestion_notes",
        description="Classement d'une promotion"
    )
    parser.add_argument("fichier", help="fichier CSV de notes (nom;note1;note2;...)")
    parser.add_argument("--export", metavar="FICHIER", help="exporter le classement en CSV")
    parser.add_argument("--json", metavar="FICHIER", help="exporter le classement en JSON")
    parser.add_argument(
        "--tri",
        choices=["nom", "moyenne"],
        default="moyenne",
        help="ordre d'affichage du classement (défaut : moyenne)",
    )
    args = parser.parse_args(argv)

    etudiants = lire_csv(args.fichier)
    etudiants_valides = {}

    for nom, notes in etudiants.items():
        if not notes:
            print(
                f"Avertissement : {nom} n'a aucune note, ignoré",
                file=sys.stderr
            )
        else:
            etudiants_valides[nom] = notes

    lignes = classer(etudiants_valides)
    lignes_affichage = lignes
    if args.tri == "nom":
        lignes_affichage = sorted(lignes, key=lambda ligne: ligne[1].casefold())

    for rang, nom, moy in lignes_affichage:
        statut = "Admis" if admis(moy) else "Ajourné"
        print(f"{rang:>3}  {nom:<12} {moy:6.2f}  {mention(moy):<10}  {statut}")

    if lignes:
        moyennes_promo = [moy for _, _, moy in lignes]
        moy_promo = moyenne(moyennes_promo)
        med_promo = mediane(moyennes_promo)
        ecart_promo = ecart(moyennes_promo)
        taux_reussite = (sum(1 for moy in moyennes_promo if admis(moy)) / len(moyennes_promo)) * 100
        print()
        print("Statistiques de la promotion :")
        print(f"  Moyenne          : {moy_promo:.2f}")
        print(f"  Médiane          : {med_promo:.2f}")
        print(f"  Écart            : {ecart_promo:.2f}")
        print(f"  Taux de réussite : {taux_reussite:.1f}%")

    if args.export:
        exporter_csv(lignes, args.export)
        print(f"Classement exporté dans {args.export}")

    if args.json:
        exporter_json(lignes, args.json)
        print(f"Classement exporté dans {args.json}")


if __name__ == "__main__":
    main()
