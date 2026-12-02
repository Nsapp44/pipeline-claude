# Contrôle au pixel contre la maquette (web ou Qt)

Compare une capture à la maquette de référence sans regarder d'image : rapport TEXTE. À lancer avant toute capture « vue par le modèle ».

```
python ~/.claude\skills\verif-ecran\verif_pixel.py --ref maquette.png --actual capture.png --out <dossier_sortie> [--seuil-pct 0.5] [--tolerance 8] [--grille 8]
```

- `--seuil-pct` : % de pixels différents toléré (défaut 0.5).
- `--tolerance` : écart par canal RVB toléré, anti-aliasing (défaut 8).
- `--grille` : découpe NxN pour localiser les écarts (défaut 8).

## Codes de sortie

- 0 : % différent <= seuil (OK).
- 1 : seuil dépassé ; `ecart.png` écrit (ref | actual | masque rouge, <= 1600 px de large).
- 2 : tailles différentes (aucun redimensionnement silencieux) ; recapturer à la taille de la maquette.

## Rapport

`rapport.txt` (<= 15 lignes, aussi sur stdout) : verdict, % global, 5 cellules les plus fautives avec % et coordonnées (x0,y0-x1,y1).

## Règles

- Ne regarder une image QUE pour les zones en écart (`ecart.png` ou cellule citée rognée).
- Qt : comparer aussi en mode sombre de Windows (maquette et capture dans le même mode).
- Le script n'écrit que dans `--out` : le choisir hors du dépôt (ex. scratchpad).
- Mode lot : `--ref <dossier> --actual <dossier>` compare tous les PNG de même nom (une ligne OK/ECART par fichier). Si écart : `zoom1-3.png` = bbox des 3 pires cellules, rognée +20 px, x2 (ref | actual) ; options `--ignore-bord N`, `--zoom X` ; ouvrir ces zooms plutôt que les images entières.
- Capture web sans coût modèle : `PW_ROOT=<dossier avec node_modules/playwright-core> node ~/.claude\skills\verif-ecran\capture_pw.cjs <url> <out.png> [larg=1440] [haut=900] [light|dark] [sélecteur]` (Chrome headless ; variable `CHROME` pour un autre chemin). Enchaîner capture puis verif_pixel dans le même Bash. Capture Qt : `qt.md`.
- Écart au pixel utile entre deux captures de même cadrage ; cadrages différents = jugement visuel.
