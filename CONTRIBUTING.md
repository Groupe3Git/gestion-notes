# Comment contribuer

## Avant de commencer
Activer les hooks du projet (une seule fois) :

    git config core.hooksPath .githooks
    git config user.email "adresse de votre compte GitHub"

## Les branches
- `main` : les versions publiees
- `develop` : le travail en cours
- `feature/<numero>-<sujet>` : une nouvelle fonction
- `fix/<numero>-<sujet>` : une correction de bug
- `release/<version>` : preparation d'une version
- `hotfix/<version>` : correction urgente depuis main

Personne ne pousse directement sur `main` ni sur `develop`.

## Les messages de commit
Format : `type(portee): message`

Exemple : `feat(notes): ajout de la moyenne ponderee`

Types permis : feat, fix, docs, style, refactor, perf, test, build, ci, chore, revert.

## Les pull requests
1. Creer la branche depuis `develop`.
2. Ecrire le test d'abord, puis le code.
3. Nettoyer avec `git rebase -i develop` avant la revue.
4. Ouvrir la PR vers `develop` avec `Closes #<numero>`.
5. Dire dans la PR si une IA a aide.
6. Un autre membre relit et approuve. La CI doit etre verte.

## Les regles
- Pas de `git push --force` sur une branche partagee.
- Aucun secret dans le depot (.env, cles privees).
- Pas de fichier de plus de 5 Mo.
