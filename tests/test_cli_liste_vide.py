from gestion_notes.__main__ import main


def test_etudiant_sans_note_est_ignore(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text(
        "Gaston;\nAlice;12;14\n",
        encoding="utf-8"
    )

    main([str(fichier)])

    resultat = capsys.readouterr()

    assert "Avertissement : Gaston n'a aucune note, ignoré" in resultat.err
    assert "Alice" in resultat.out
    assert "Gaston" not in resultat.out
