---
name: ideation
description: "À appeler DÈS que l'utilisateur décrit quelque chose de flou à créer : motif, ornement, logo, ambiance, mise en page, « propose-moi », « fais-moi des idées », « un truc beau », deux variantes à inventer. Guide l'idéation : reformuler, rechercher des références, 2-3 pistes en pop-up, essais, choix, AVANT de dessiner ou déléguer."
---

# Idéation (intention floue = on guide, on ne dessine pas à l'aveugle)

Règle source : `~/.claude/docs/travail_creatif.md`. Ce skill est le déclencheur.

1. **Reformuler** l'intention de l'utilisateur en une ligne (+ contraintes de fabrication : vinyle découpé = 1 couleur, traits >= 0,8 mm, pas d'îlot < 2 mm2, épilable d'un seul tenant ; gravure laser ; impression UV).
2. **État des lieux** : projets voisins (ex. boîte du chien), puis `chercheur-web` (15 recherches mini, GitHub/GitLab, annuaires, références visuelles vivantes).
3. **2-3 pistes** dans UN pop-up `AskUserQuestion`, chacune avec une référence concrète (lien, capture, exemple) ; rien de probant = le dire, ne jamais inventer de référence.
4. **Essais rapides** sur la piste choisie (esquisses/rendus), montrés à l'utilisateur ; aucune ne colle = reformuler et re-chercher.
5. **Seulement après son choix** : déléguer le dessin ou la modélisation (`architecte`, `executant`). Interdit de lancer un agent de design avant le choix.
6. Nommer ce skill dans le brief de l'agent qui dessine ensuite.

Exclu : retouche précise sur un dessin déjà choisi.
