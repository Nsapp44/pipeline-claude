---
name: publier-repo
description: "Préparer et publier un dépôt GitHub public (README, anonymisation, scan des secrets) avant tout git push public ; à utiliser pour « publie sur GitHub », « mets le repo en public »."
---

# Dépôt public : créer, puis publier sans fuite

Deux flux : **A. créer** le dépôt (README, docs, anonymisation), **B. publier** (scan anti-fuite avant tout push). Un dépôt existant à mettre à jour = B seulement.

## A. Créer un beau dépôt public
Référence pour le ton et la structure : le dépôt `publication/repo` (Optimisation Pipeline IA).

**1. État des lieux** : licence du projet et de tout code repris (upstream, bibliothèques) écrite dans le README avec l'auteur d'origine ; dire à l'utilisateur si l'usage commercial est permis ; absente ou douteuse = ne pas copier, prévenir. Chercher des dépôts similaires pour s'en inspirer ; texte repris seulement sous licence permissive.

**2. Anonymiser** (dans une COPIE de publication, jamais dans la source) : noms réels, prénoms (de personnes ET de personnages), chemins (`~`), e-mails, noms de projets privés, hashs de branches privées → génériques. Ajouter chaque nouveau nom privé à `mots-interdits.txt` (§B). Corriger aussi la source locale, sinon la prochaine synchronisation remet le nom.

**3. Contenu**
- **README.md** (base Best-README-Template, Unlicense ; contrôle final avec readme-checklist, CC0) : 1) titre + accroche d'une phrase + badges utiles ; 2) **Aperçu** : 2-4 captures sur DONNÉES FICTIVES (fausses conversations, faux prénoms), jamais de vraies données ; 3) démarrage rapide (3-5 commandes copiables, testées) ; 4) comment ça marche (schéma court) ; 5) tableau « Je veux changer… → où » ; 6) FAQ / dépannage (vrais pièges rencontrés) ; 7) confidentialité (ce qui reste en local, ce qui sort) ; 8) licence + crédits.
- **docs/** : `PERSONNALISER.md`, `ARCHITECTURE.md`, `DEPANNAGE.md`.
- **CLAUDE.md** + **AGENTS.md** court qui le référence (ou l'inverse : `CLAUDE.md` = `@AGENTS.md`) à la racine, pour qu'un Claude sache installer, lancer, personnaliser : commandes exactes, carte des fichiers, pièges. Court (< 15 Ko).
- `LICENSE`, `.gitignore` (pas de `.env`, venv, caches, captures brutes).

**4. Captures sans navigateur installé** (méthode « canvas ») : dans la page, `canvas.toDataURL('image/png')` dans `requestAnimationFrame(()=>requestAnimationFrame(...))` (sinon image noire) → `fetch` POST vers un petit récepteur local Python `http.server` (~30 lignes : `do_POST` lit le base64 et écrit le PNG dans `assets/`, répond avec les en-têtes CORS `Access-Control-Allow-Origin/Methods/Headers` et gère `OPTIONS`). Lancer le backend du dépôt avec `PYTHONPATH` sur son dossier (sinon le venv sert une autre copie du code, captures aux anciens noms). Ouvrir l'appli sur données fictives, déclencher l'export, vérifier chaque image (texte lisible, aucune donnée réelle). Plus de 2-3 captures → dans un agent.

## B. Publier sans fuite (avant TOUT push)
1. `bash ~/.claude/skills/publier-repo/scan.sh <dossier du dépôt>` (liste des mots : `mots-interdits.txt`, à côté, hors dépôt, limites de mot `\b`).
2. **PROPRE** : push normal.
3. **TROUVÉ dans l'arbre seulement** : corriger le fichier, nouveau commit, push normal.
4. **TROUVÉ dans l'historique** : réécrire (`git filter-branch --tree-filter` + sed, ou `git filter-repo --replace-text`), vérifier avec `scan.sh`, puis **push forcé (`--force-with-lease`) uniquement après le « ok » explicite de l'utilisateur**. Prévenir que les anciens hashs restent visibles côté GitHub un moment (purge = support GitHub).
5. Corriger aussi la source locale (dossier d'où vient la copie publiée).
6. Ajouter à `mots-interdits.txt` tout nouveau nom privé rencontré. Ne jamais écrire ces noms dans un dépôt public.
7. Secrets : si `gitleaks` est installé, `gitleaks git` et `gitleaks dir` en complément (MIT).
8. Après push : relire le README rendu sur GitHub (images, liens, schéma). Push normal seulement ; jamais `--force` sans « ok » explicite.

Piège : un `grep -i` sur un mot court matche dans d'autres mots (ex. « adaptation ») ; vérifier la diff avant de conclure à une fuite.
