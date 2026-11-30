import json

from gestion_notes.__main__ import main


def test_cli_export_json(tmp_path):
    csv_file = tmp_path / "notes.csv"
    out_json = tmp_path / "classement.json"
    csv_file.write_text("Carine;17;17\nAbena;13\n", encoding="utf-8")

    main([str(csv_file), "--json", str(out_json)])

    assert out_json.exists()
    data = json.loads(out_json.read_text(encoding="utf-8"))
    assert len(data) == 2
    assert data[0]["nom"] == "Carine"
    assert data[0]["moyenne"] == 17.0
    assert data[0]["mention"] == "Très bien"
