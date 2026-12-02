---
name: verif-ecran
description: "Vérifier un écran avant de dire « fini » : capture d'une appli Qt ou d'une page web (mobile, tablette, desktop), contrôle contre la maquette, mode sombre Windows ; à utiliser pour « vérifie l'écran », « capture », « compare à la maquette »."
---

# verif-ecran

Obligatoire avant « fini » sur tout écran, page ou composant modifié. Lire seulement le fichier du cas concerné.

| Cas | Fichier | Outil |
|---|---|---|
| Appli / maquette Qt (PySide6) : capturer, mode sombre, mesurer | `qt.md` | scripts de capture du projet |
| Comparer un rendu à la maquette validée (web ou Qt) | `pixel.md` | `verif_pixel.py`, `capture_pw.cjs` |
| Page web : mobile / tablette / desktop | `responsive.md` | navigateur intégré |

## Règles communes

- **Thème sombre de Windows** : l'écran fixe lui-même fond ET texte (jamais de couleur « par défaut »). Vérifier chaque écran, dialogue et popup en mode sombre avant de livrer.
- Le contrôle au pixel prouve la conformité à la maquette, pas la qualité de design : le jugement visuel reste à faire sur les zones en écart.
- Plus de 2-3 images à regarder : agent (`testeur` pour lancer et rapporter, Sonnet pour lire et lister les défauts), pas le fil principal.
- L'agent qui construit les écrans ne boucle pas « je capture, je regarde » : la vérification visuelle se fait à part.
- Écrire les scripts avec l'outil Write, jamais avec un heredoc bash (les `\` deviennent des caractères de contrôle).
- Conception des écrans : `qt-ui-design`. Maquette à valider sur claude.ai : `maquette-canevas`.
