# Captures d'écrans Qt (PySide6) : hors écran, mode sombre, mesures

Méthode issue de la maquette Cotatio (10/2026) : `capture.py` (25 états à 1920 × 1200) et `diff_sombre.py` (7 sur 7 IDENTIQUE attendu). Ces scripts d'exemple ne sont plus à l'emplacement d'origine (ancien chemin ~/... introuvable) : les recréer dans le projet sur ce modèle.

## 1. Rendre l'appli pilotable par état

- La fenêtre principale expose `afficher(etat)` : place l'appli dans un état nommé (écran, fausses données, dialogue ouvert) et renvoie le dialogue modal s'il y en a un, sinon `None`.
- La liste `ETATS` est dans `capture.py`. Un état finissant par `_bas` capture l'écran défilé tout en bas.

## 2. Capturer hors écran

1. Variables d'environnement, avant d'importer Qt :
   - `QT_QPA_PLATFORM=offscreen`
   - `QT_QPA_FONTDIR=C:\Windows\Fonts` (sinon textes en carrés)
   - `QT_SCALE_FACTOR=1.5` (écran à 150 % : 1280 × 800 donne 1920 × 1200)
   - `PYTHONIOENCODING=utf-8` dans le shell
2. Pour chaque état : nouvelle fenêtre, `resize`, `show()`, `processEvents()`, `afficher(etat)`, `processEvents()` x3, `grab()` puis `save()`, `close()` + `deleteLater()`. Une fenêtre neuve par état évite qu'un état déborde sur le suivant.
3. Dialogue modal : `dlg.grab()` à part, collé au centre de la fenêtre sur un voile noir 60/255, cadre `#767676`.
4. Quelques états seulement : `python capture.py --etats a,b --sortie captures/_tmp`.

## 3. Contrôle « Windows en mode sombre »

- Capturer deux fois les mêmes états : normalement, puis avec `--sombre` (palette proche de Windows sombre `#202020` / `#2B2B2B` / texte `#FFFFFF`, via `palette_sombre()`, et `app.styleHints().setColorScheme(Qt.ColorScheme.Dark)`, Qt 6.8+).
- Comparer au pixel avec `PIL.ImageChops.difference(...).getbbox()`.
- **Attendu : IDENTIQUE pour chaque état.** C'est le cas quand l'appli fixe elle-même fond et texte : style Fusion, palette claire explicite, QSS avec `background` et `color` sur chaque widget stylé.
- Si DIFFÉRENT : `diff_sombre_<etat>.png` montre la zone fautive ; `diff_sombre.py` sort avec le code 1 (0 si tout IDENTIQUE).
- Au moins un état par écran, plus chaque dialogue et chaque popup.

## 4. Mesurer plutôt que regarder

```python
fen = FenetreX(); fen.resize(1280, 800); fen.show(); app.processEvents()
fen.afficher(etat)
for _ in range(3): app.processEvents()
print([(w.accessibleName() or "?", w.width(), w.height()) for w in fen.findChildren(QProgressBar)])
```

- **Ne pas filtrer avec `isVisible()`** : un widget d'une page de pile non affichée passerait inaperçu (une barre de 64 × 10 a déjà été manquée ainsi).
- Tailles en pixels logiques, avant le facteur 1.5.
- Piège QSS : `min-height` / `max-height` portent sur le contenu, la bordure s'y ajoute (barre de 12 px + bordure 1 px = 14 px). Fixer la hauteur dans le code avec `setFixedHeight` / `setFixedSize`.

## 5. Regarder les captures

- Plus de 2-3 images : agent Sonnet qui lit les PNG, découpe/agrandit les zones douteuses (`Image.crop`) et rend une liste courte de défauts (texte coupé, alignement, état vide, contraste).

## Piège

- Un état qui plante fait sortir `capture.py` avec un code non nul : lire sa sortie avant de regarder les images.
