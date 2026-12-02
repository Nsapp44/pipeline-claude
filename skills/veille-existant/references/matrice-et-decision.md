# Matrice, tri, recalcul et décision

Quand la lire : en mode tri de `veilleur`, ou à chaque fois que l'utilisateur ajoute, retire ou assouplit une contrainte.

## Matrice (calculée depuis les fichiers d'options, sans web)
- Lignes = TOUTES les options (y compris [FOLLE] et écartées) ; colonnes = contraintes ; case = ok / viole / ? (+ valeur courte : « Ø6 », « 12 € »).
- Colonne finale : verdict (retenue / à discuter / écartée) + raison en quelques mots. Les verdicts ne vivent qu'ici.
- Contrainte « dure » (viole = écartée) ou « souple » (viole = pénalité) ; le demander à l'utilisateur si flou.
- Case « ? » : la colonne manque dans le fichier d'options ; la compléter (un seul ciblé), jamais deviner.

## Méthodes de tri
- **Pugh** : une option de référence ; chaque autre est +, = ou - par critère ; somme visible.
- **Matrice pondérée** : critères ET poids affichés ; pondération par rang (le rang 1 pèse le plus) plutôt que des pourcentages inventés ; calcul par script ou tableau, pas de tête.
- **Matrice morphologique (Zwicky)** : sous-fonctions en lignes, options en colonnes, un assemblage = un choix par ligne ; filtre de cohérence OBLIGATOIRE (paires incompatibles listées) avant de compter, sinon explosion combinatoire.
- **Make-or-buy** : coût, délai, risque, disponibilité du STEP, maîtrise de la cote ; décision par sous-fonction.
- **Wizard of Oz / illusion** : pour une maquette, retenir l'option qui donne l'effet avec le moins de réel derrière (proxy du commerce, trucage) et noter ce qui est truqué.

## Recalcul sans nouvelle recherche
- Contrainte ajoutée / retirée / assouplie, ou « finalement on peut utiliser ça » : recalcule les colonnes concernées à partir des fichiers.
- Nouvelle recherche SEULEMENT si la contrainte ouvre un champ non couvert (nouvelle sous-fonction) : un seul lot ciblé.
- Les écartées restent dans la matrice avec leur raison (« ça tient encore ? »).

## Décision
- Fil principal : un pop-up `AskUserQuestion` par sous-fonction ou groupe cohérent, 2-4 options, recommandation en premier, compromis en une ligne chacune. Pendant qu'il hésite, continuer les autres sous-fonctions.

## SUIVI du chantier (réécrire la section, pas empiler)
- Nomenclature : pièce | acheté ou fabriqué | référence | cotes | lien / STEP | licence.
- Contraintes en vigueur (date de chaque changement).
- Options écartées + raison (une ligne chacune).
- Questions en attente et lignes NON VÉRIFIÉ.
