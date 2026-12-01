from gestion_notes.classement import classer


def test_ex_aequo_ordre_alphabetique():
    etudiants = {
        "Bella": [13.0],
        "Abena": [13.0],
        "Carine": [17.0],
    }
    resultat = classer(etudiants)
    assert resultat == [
        (1, "Carine", 17.0),
        (2, "Abena", 13.0),
        (3, "Bella", 13.0),
    ]
