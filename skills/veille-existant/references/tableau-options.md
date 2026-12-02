# Fichier d'options par sous-fonction (des faits, pas des verdicts)

Quand la lire : en mode veille (colonnes à remplir, familles, marquages) ou pour fusionner les fichiers de plusieurs lots.

## Principe
Un fichier par sous-fonction, dans le dossier de veille du projet (ex. `veille/roues.md`). Il garde des FAITS datés ; les verdicts (retenue / écartée) n'existent que dans la matrice (matrice-et-decision.md). Ajouter ou retirer une contrainte ne refait donc pas la recherche. Si une contrainte exige une colonne absente (ex. diamètre d'axe), compléter CETTE colonne seulement.

## Colonnes (une ligne par option)
| Famille | Option | Ce que c'est | Cotes / prix / dispo | Fichier CAO | Licence | Illusion (maquette) | Statut | Source (URL, date) |

- Option : nom, modèle ou référence réels, jamais inventés.
- Cotes : valeurs lues sur la fiche (diamètre, entraxe, axe, tension, masse, prix) ; sinon « ? ».
- Fichier CAO : STEP officiel, modèle communautaire, ou « aucun » (fabriquer ou modéliser).
- Licence : fichier et code ; usage commercial oui / non / inconnu.
- Illusion : si la cible est une maquette, quel substitut du commerce, trucage ou proxy donne le même effet visuel ou fonctionnel ; sinon « n/a ».
- Statut : vérifié (page lue) ou NON VÉRIFIÉ.

## Familles imposées
Acheter / détourner d'un autre domaine / fabriquer / se passer de la fonction / autre approche. Minimum 2 options par famille, sinon « rien de probant après N recherches » en tête de la famille. Aucune élimination pendant la collecte.

## Marquages
- **[FOLLE]** : hors contraintes ou peu réaliste, gardée car elle peut ouvrir une idée ; dire quelle contrainte elle viole.
- **[FABRIQUER]** : rien dans le commerce, approche de fabrication proposée.
- **NON VÉRIFIÉ** : page bloquée ou donnée absente ; jamais de valeur plausible.

## Qualité
- 5-8 pistes minimum par sous-fonction quand elles existent ; moins = justifier.
- Pas de doublon déguisé : même produit chez 3 vendeurs = une option, 3 liens.
- Les pièces retenues alimentent la nomenclature « acheté / fabriqué » du SUIVI ; pour la CAO, leurs cotes réelles font autorité (`cao-depuis-image`, phase A-ter).
