from gestion_notes.__main__ import main


def test_cli_statistiques_promotion(tmp_path, capsys):
    csv_file = tmp_path / "notes.csv"
    csv_file.write_text(
        "Alice;14;16\nBob;8;10\nChloé;12;12\n",
        encoding="utf-8",
    )

    main([str(csv_file)])
    out = capsys.readouterr().out

    assert "Statistiques de la promotion" in out
    assert "Moyenne          : 12.00" in out
    assert "Médiane          : 12.00" in out
    assert "Écart            : 6.00" in out
    assert "Taux de réussite : 66.7%" in out
