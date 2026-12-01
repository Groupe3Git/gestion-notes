from gestion_notes.__main__ import main


def test_cli_affiche_admis_et_ajourne(tmp_path, capsys):
    csv_file = tmp_path / "notes.csv"
    csv_file.write_text(
        "Carine;17;17\nDaouda;9.33\n",
        encoding="utf-8",
    )

    main([str(csv_file)])
    out = capsys.readouterr().out
    lignes = [line.strip() for line in out.splitlines() if line.strip()]

    ligne_carine = next(line for line in lignes if "Carine" in line)
    ligne_daouda = next(line for line in lignes if "Daouda" in line)

    assert ligne_carine.endswith("Admis")
    assert ligne_daouda.endswith("Ajourné")
