# Projet 3 — Knight's Tour as a CSP (objectifs 1 et 2)

Énoncé : `Project 3.pdf` (Dr. Meriem SEBAI, USTHB, 2026/2027, non versionné). Ce dossier contient :
- l'**objectif 1** : le tour du cavalier résolu par un backtracking simple (`backtracking.py`, Figure 3.7 du cours) ;
- l'**objectif 2** : le backtracking avec l'heuristique **MRV** (chapitre 3, section 3.3.2.1) dans `heuristics.py`.

## Lancer

```
python csp/main_backtracking.py     # objectif 1 : backtracking simple
python csp/main_heuristics.py       # objectif 2 : backtracking + heuristiques CSP
python csp/benchmark_csp.py         # compare objectif 1 vs objectif 2
python csp/test_csp.py              # 11 tests (objectifs 1 et 2)
python main.py                      # interface (toggle simple / heuristiques dans le menu)
```

## La formulation (comme dans le PDF)

| PDF | Où dans le code |
|---|---|
| Variables X0…X63, Xk = position du cavalier au coup k | `Knight.assignment` (liste des positions) |
| X0 = (0,0) | `START` dans `knight_csp.py` |
| Domaine D(Xk) : cases non visitées accessibles depuis Xk-1 | `Knight.possibleMoves()` |
| Contrainte 1 : mouvement en L | `consistent` (via `legal_knight_moves`) |
| Contrainte 2 : All-Different | `consistent` (`move not in assignment`) |
| Contrainte 3 : bords de l'échiquier | `consistent` (0 ≤ ligne, colonne < 8) |
| `knight.addMove(move)` / `knight.removeMove()` | `Knight.addMove` / `Knight.removeMove` |
| `backtracking(knight)` | `backtracking.py`, recopié du PDF sans modification |

Une position est `(ligne, colonne)` comme dans l'énoncé ; `(0,0)` est la case en haut à gauche.

## Fichiers

```
knight_csp.py         classe Knight (+ compteur nodes = coups essayés)
backtracking.py       la fonction backtracking(knight) du PDF (objectif 1)
heuristics.py         classe HeuristicKnight (MRV dans possibleMoves) + backtracking_heuristic (objectif 2)
main_backtracking.py  lanceur terminal objectif 1
main_heuristics.py    lanceur terminal objectif 2
benchmark_csp.py      comparaison objectif 1 vs objectif 2
test_csp.py           11 tests (domaine, contraintes, backtracking, MRV, impasses)
TODO.md               ce qui est fait / à faire
```

L'interface (dossier `gui/`) utilise ces classes dans l'écran **Play** (`gui/game_screen.py`) via
`gui/csp_job.py` avec les boutons « Solve with CSP (Backtracking) » et « Solve with CSP (Heuristics) ».

## Résultats

- **Objectif 1 (backtracking simple) :** un tour complet de 64 cases en ~0,2–0,3 s (**34 812 coups essayés**, 34 749 retours en arrière).
- **Objectif 2 (MRV) :** un tour complet de 64 cases en **~1 ms** (**63 coups essayés**, **0 retour en arrière**).

## Un point à expliquer : l'ordre des 8 mouvements

Le backtracking simple essaie les mouvements dans l'ordre de `KNIGHT_MOVES`, sans réfléchir. Cet
ordre décide de tout : sur une centaine d'ordres testés, presque aucun ne trouve de tour (plus d'un
million d'essais sans résultat). L'ordre gardé est le seul qui trouve un tour vite. L'algorithme
reste celui du PDF, seul l'ordre de la liste a été choisi. C'est précisément ce que les heuristiques
de l'objectif 2 doivent remplacer par un vrai critère.

## Ce que montre l'écran « CSP backtracking (step by step) »

- les variables assignées (X0…Xk), les points = le domaine de la prochaine variable ;
- une croix rouge quand le cavalier est dans une impasse, puis il revient en arrière ;
- les coups essayés, les retours en arrière, la profondeur maximale.

Il montre que le backtracking simple passe presque tout son temps entre 55 et 63 cases, à défaire
et refaire la fin du parcours.
