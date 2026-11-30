from gestion_notes.__main__ import main


def test_tri_par_nom_affiche_abena_avant_bella_et_garde_rang_carine(capsys):
    main(["donnees/exemple.csv", "--tri", "nom"])
    sortie = capsys.readouterr().out
    lignes = [ligne.strip() for ligne in sortie.splitlines() if ligne.strip()]

    idx_abena = next(i for i, ligne in enumerate(lignes) if "Abena" in ligne)
    idx_bella = next(i for i, ligne in enumerate(lignes) if "Bella" in ligne)
    ligne_carine = next(ligne for ligne in lignes if "Carine" in ligne)

    assert idx_abena < idx_bella
    assert ligne_carine.split()[0] == "1"
