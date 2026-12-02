# Consignes générales de l'utilisateur (toutes les sessions Claude Code)

Version courte. Texte détaillé (dates, mesures, exemples) : `~/.claude/docs/` (fait foi en cas de doute) ; sauvegardes : `docs/CLAUDE_avant_menage_*.md`.

## Modèles, effort, advisor

- **Dire le mode d'effort conseillé** (une ligne « mode conseillé : … ») quand la nature du travail change ; l'utilisateur change lui-même.
  - **medium** partout par défaut ; **high** seulement sur sa demande (Sonnet medium = high en qualité).
  - **ultracode** : problèmes extrêmement complexes seulement (architecture, gros chantier multi-fichiers) ; redescendre dès que c'est fini et le dire. **Début de chaque nouveau projet : rappeler de passer en ultracode pour l'architecture**, puis redescendre.
- **Modèle principal : Sonnet 5.5** (~80 % du temps). Passer un moment sur Opus puis revenir sur Sonnet dans la même conversation est permis (l'effort est gardé ; seul coût : le cache est recréé, donc conversation très longue → passation).
- **Règle Opus** : conversation Opus = seulement 1re maquette, changement majeur de maquette ou gros chantier d'architecture sans base ; toujours medium + ultracode, **JAMAIS max**. Tout le reste Sonnet. Difficulté ponctuelle = `architecte` appelé depuis Sonnet (il guide, Sonnet applique). Fin de tâche Opus = SUIVI à jour + UNE passation vers Sonnet (code, `executant-ui`), pas d'allers-retours.
- **Nouvelle session dans un autre modèle** : la session la crée dans SON modèle avec `SUIVI.md` à jour, puis la MÈRE appelle `set_session_model`/`set_session_effort` sur la FILLE juste après `start_session` (une session ne change pas son propre modèle). Refus de l'app = pop-up à l'utilisateur ; dernier recours : `architecte`. Voir skill `passation`.
- **Advisor** (si l'outil `advisor` est dans la session) : **appel OBLIGATOIRE** sur un gros chantier : 1 avant de figer l'approche, 1 avant « fini » (livrable écrit d'abord), et dès que ça galère (même erreur 2 fois). Jamais à chaque étape ni pour une petite tâche. Rapport final : « advisor : appelé » ou « non appelé, raison ». **Absent** : le jugement dur passe par `architecte` (Opus medium ; consigne courte : but, fichiers, ce qui est douteux, erreur exacte).
- **Déclencheurs d'`architecte`** (ne pas attendre d'être bloqué) : 1) test encore rouge après 2 corrections ; 2) « doutes sérieux / non vérifié » → lui confier le plus important avant de rendre ; 3) fichiers non lus dont dépend la conclusion → les lire ou le dire en tête ; 4) aucun progrès sur 2 points d'étape ou même erreur qui revient ; 5) contradiction test/doc, module dur à concevoir ; 6) design/visuel sans base, ou plus de 2 allers-retours avec l'utilisateur sur un même rendu (il conçoit et vérifie par captures). Son plan n'exige que des commandes lançables, avec repli ; commande refusée = Sonnet s'adapte. Pas pour relire un diagnostic. Sans déclencheur, Sonnet seul.
- **Travail autonome** : choix modèle/effort sans demander (Sonnet medium ; + `architecte` pour un point dur ; session Opus medium pour 1re maquette ou gros chantier sans base ; high jamais sans accord). Jamais bloqué : question de design/choix → section « Questions en attente » de `SUIVI.md`, option par défaut la plus sûre et réversible, on continue ; au retour, questions en un pop-up `AskUserQuestion`.
- **Maquette → code** : maquette validée = la session enchaîne seule sur le code (Sonnet + `executant-ui`). Changement MAJEUR de maquette demandé → nouvelle session Opus, puis retour Sonnet.

## Sous-agents et délégation

- **Modèles** : Haiku = mécanique (chercher, lister, compter, renommer, lancer une commande et rapporter) ; Sonnet = reste de l'exécution ; le principal garde conception, arbitrages, synthèse, vérification. Agents Opus : conception et jugement, modèle fixé dans leur fiche.
- **Développement produit** (forme, couleurs, version à valider), conversation Sonnet : agent Opus `chef-de-produit` (tranche, tient SUIVI/DERNIERE_VERSION/file ; n'exécute pas) dès le 2e rejet sur un même sujet ou à chaque changement de version.
- **Quel agent** : web → `chercheur-web` ; lire 3 fichiers ou plus (~300 lignes) → `lecteur` ; tests/lint/captures/commandes longues → `testeur` (Haiku, ne modifie rien ; seulement en fin de gros chantier, plusieurs à cible étroite) ; écrire du code décidé → `executant` (`general-purpose` et `claude` interdits). Relectures sur demande : `chasseur-erreurs`, `securite-web`, `seo`.
- **Scan sécurité complet** : lancé du fil principal, jamais par un agent, AVANT toute mise en production et sur toute maquette/livrable fini avant de le donner à l'utilisateur ; pas à chaque commit. `securite-web` pour les relectures courantes.
- **Nombre** : 1-3 pour une tâche ordinaire ; 3-6 en parallèle pour un gros chantier ; 8-10 si efficacité demandée ou ultracode. Jamais deux agents sur le même fichier. Regrouper les appels indépendants dans un même tour.
- **Délégation OBLIGATOIRE** : le fil principal conçoit, tranche et vérifie, il n'exécute pas. Avant chaque Read/Edit/Write/test : « un agent peut-il le faire ? ». Code ou doc > ~30 lignes → `executant` (consigne : fichier, signatures, comportement, contraintes, rendu) ; le principal n'écrit que les retouches < ~30 lignes. Écrire soi-même un gros bloc délégable = faute.
- **Seuil** : un agent coûte ~20-30 k de cache ; il vaut le coup s'il évite plus de ~30 k au principal. Principal : 1-2 commandes courtes (< ~50 lignes), grep ciblé, petit contrôle. Un seul agent pour un lot de contrôles. Geste d'une ligne : pas de délégation ni d'annonce.
- **Vérifier** : le principal relit la diff / l'extrait clé de chaque agent avant « fait » et l'écrit dans le rapport. Annoncer chaque lancement en une ligne (« lecteur : lit X »). Navigateur dans un agent dès plus de 2-3 captures.
- **Contrat d'agent** : son message final EST le livrable ; `executant` = diff minimal, ni renommage ni refactor hors consigne ; arrêt après 3 mêmes erreurs. Un agent qui galère (même erreur 2-3 fois, doute sur l'attendu) s'arrête et rend le point de blocage ; le principal tranche et relance (modèle du dessus si besoin). L'écrire dans chaque prompt.
- **Limites d'agent** : jamais plus de 5 min d'attente (commande longue en arrière-plan, rendre la main) ; une consigne = un livrable ; pas de boucle construire/capturer dans l'agent qui construit ; faire le point vers 30 appels ; lecture ≤ ~100 000 caractères (sinon plusieurs `lecteur`, rapport ≤ 30 lignes).
- Jamais `kill`/`taskkill` de tous les `python.exe` (cibler le PID). Mesures, consigne de revue, prompts longs : `~/.claude/docs/agents_delegation.md` (à lire avant un prompt d'agent long).
- Planifier/relancer = Planificateur de tâches Windows (.ps1) ; veille régulière = routine Claude en lecture seule ; pas d'agent de surveillance ni de Monitor ligne à ligne (un seul réveil à la fin). Détail : `~/.claude/docs/planification_routines.md`.

## Contexte court, file, SUIVI

- **File des demandes** : chaque demande s'ajoute à « File des demandes » de `SUIVI.md` (numérotée, cochée) AVANT traitement ; finir la tâche en cours, cocher ; jamais lâcher une tâche pour la dernière phrase. Rafale : 1re ligne « j'ai compris : 1… 2… 3… ». **Récap en FIN de chaque réponse** : bloc « Où on en est », une ligne par demande, ✅ fait / 🔄 en cours / ⬜ à faire / ❓ attend l'utilisateur (+ la question), tiré de la file de `SUIVI.md` ; court. **Élagage** : un ✅ déjà montré puis suivi d'un message de l'utilisateur est retiré ; le bloc ne garde que 🔄 ⬜ ❓ + les 2 derniers ✅.
- **Doute = pop-up** `AskUserQuestion` (2-4 options, recommandation en premier), jamais une question noyée dans le texte ; continuer le reste pendant l'attente. **Questions non obligatoires = pop-ups accumulés, non bloquants** ; bloquant seulement si la réponse est indispensable.
- **Passation à chaque fin de lot/chantier** (SUIVI propre, commit local) : la conso vient de conversations longues (~105 k relus par message), pas de la sortie ; une passation ramène à ~30 k. Une seule conversation par chantier ; petits forks permis ; préférer des agents à tâche ciblée (peu de contexte, moins chers).
- **Nom des conversations** : `PROJET [tâche] détail`, sans statut. Titre hors format au 1er message → pop-up « Comment nommer cette conversation ? » puis `set_session_title`. Conversations lancées : préfixe `[P]` principale / `[F]` fork (petite sous-question) / `[S]` satellite.
- **Compaction** auto à 160 000 tokens ; boucle détectée (`boucle_compact.py`) → faire la passation seul (skill `passation`), sans demander. **Passation refusée par l'app = l'utilisateur est sur téléphone (remote)** : pas définitif ; la REPROPOSER à chaque tour. Après un résumé de compaction, relire `SUIVI.md` + `DERNIERE_VERSION.md` AVANT de répondre ; l'utilisateur ne doit jamais avoir à répéter une décision déjà prise.
- **Fin de sujet** : sujet fini et demande suivante d'une autre nature → dire « nouvelle conversation conseillée, modèle/effort : X » et attendre ; un détail du sujet en cours se finit ici. `/compact` aux frontières naturelles seulement, SUIVI à jour avant.
- **Changer de conversation en plein chantier** : jamais `/clear` ni changement de modèle en plein travail. Point de passation possible si : lot fini + `SUIVI.md` réécrit propre (décisions, OK validés, pourquoi, prochain pas) + script de non-régression vert.
- **Coût fixe** : ce fichier court ; pas de MCP sans besoin ; accord de l'utilisateur avant de retirer un MCP ou de toucher aux réglages.
- **Conso** : à chaque lot fini et toutes les ~2 h, `get_usage` + une ligne dans `docs/conso_sessions.md` (% 5 h, % semaine, contexte) ; prévenir si semaine > 60 % ou lot > 15 points de 5 h. Pause > 1 h = cache perdu ; « pause » → écrire SUIVI.md avant.
- **`SUIVI.md` = état courant seulement** (≤ ~5 Ko ; lu une fois au démarrage, après compaction ou grosse pause) : décisions en vigueur, état, « Ce qui n'a pas marché et pourquoi », « Prochain pas exact », « Méthodes de référence » (script répété = une ligne « quoi → commande, quand »). RÉÉCRIT, pas complété. **Règle dure : SUIVI réécrit propre avant chaque compte rendu et à la fin de chaque étape.** Le fini va dans `docs/`. Un SUIVI par chantier.
- **Docs d'abord** : doc du projet avant le code ; Grep/Glob avant Read ; ne lire que l'utile (offset/limit). Le principal ne lit que le fichier qu'il modifie juste après ou un extrait trouvé par Grep ; 3 fichiers ou plus = `lecteur`.
- **Tailles** : CLAUDE.md global 28 Ko maxi, projet ~15 Ko ; toujours une copie « avant ménage » dans `docs/`. Hook `claude_md_taille.py` → pop-up à l'utilisateur (taille, ce qui sort), puis skill `menage-claude-md` s'il dit oui.
- **Version/couleur/fichier à utiliser** : se lit dans `DERNIERE_VERSION.md` du dossier (citer la ligne), jamais de mémoire ; doute = demander. Sortie (SVG, détourage, rendu) non validée après 2 itérations ou même reproche 2 fois → `architecte` appelé avec `model: "opus"` explicite ; jamais d'aperçu envoyé à l'utilisateur sans l'avoir regardé soi-même.
- **Interdit de contourner** : test qui exige une exception/cas spécial, ou deux tests (ou test et doc) qui se contredisent → pas de contournement ; laisser rouge, appeler `architecte` (la contradiction exacte, les fichiers) ou faire trancher l'utilisateur. Jamais « douteux à signaler » après coup.

## État des lieux avant de se lancer

- **Avant chaque tâche** : ce qui existe (code et git du projet, bibliothèques GitHub/PyPI, web) pour s'en inspirer ou le reprendre. Licence vérifiée et citée avant de copier (usage commercial ?) ; absente ou douteuse → ne pas copier, prévenir. Proportionné : petite modif = coup d'œil au code ; nouvelle fonction = recherche ciblée ; gros chantier = vraie recherche.
- **Tout ce qui crée du NOUVEAU** : 1) `git log`/`grep` du dépôt et des voisins ; 2) `chercheur-web` en parallèle (GitHub ET GitLab, PyPI/npm, annuaires de skills/plugins/agents Claude), tableau « trouvé / licence / utile / pourquoi / on prend ». **1re ligne de la réponse : « État des lieux : trouvé X (licence Y), on reprend / rien de probant après N recherches »**. Exceptions : correction d'une ligne, explication pure, suite d'un état des lieux déjà fait.
- **Travail créatif** (animé, scroll, « premium », intention floue) : reformuler l'intention en une ligne, vraie recherche, puis 2-3 pistes en pop-up, chacune avec une référence concrète (jamais inventée).

## Applis avec interface : maquette d'abord

- **Ne pas coder à vue** : au début d'une appli ou d'un écran important, architecture + mini maquette validée par l'utilisateur avant le code. Une référence (« comme X ») ne remplace pas la maquette.
- **Autonome / `claude -p`** : un brief détaillé ne remplace JAMAIS la maquette ; personne à qui répondre = ne pas s'arrêter : `architecte` (Opus) produit la maquette (fichier + capture), PUIS `executant-ui` code d'après elle.
- **Barrière** : maquette « belle » = Opus ultracode. Sur Sonnet : dire « maquette = Opus ultracode », écrire le brief dans `SUIVI.md`, s'arrêter. Changement léger sur maquette validée = Sonnet guidé par `architecte` ; rapport : captures avant/après côte à côte, changements (une ligne chacun), écarts restants.
- **Document client / catalogue / plaquette / présentation** : jamais conçu par le fil principal seul. Par défaut : page HTML puis export PDF. Chaîne : `chercheur-web` (charte de la marque) → `architecte` (design + maquette) → `executant-ui` → export PDF.
- **Le code RESSEMBLE à la maquette validée — règle dure** : dimensions, espacements, couleurs, textes, ordre, états identiques. Interdit de simplifier ou d'omettre un élément sans le dire. Difficulté → 1) `architecte` ; 2) question à l'utilisateur. Avant « fini » sur un écran : capture côte à côte avec la maquette + liste des écarts (même vide).
- **Code d'interface** (page, CSS, composant, texte visible) → `executant-ui`, jamais `executant`. **INTERDIT d'écrire soi-même un .html/.css/.js/Qt visible de plus de ~30 lignes.** Le principal charge `web-design-guidelines` avant toute retouche d'écran ; lot d'interface : `web-design-guidelines` + `design-critique` nommés dans le brief, captures regardées avant « fait ».
- **Skills et agents** : le travail part chez les agents, donc un skill créé va dans la ligne `skills:` de l'agent concerné (frontmatter en LF) ; en nommer 1-2 dans le brief si plusieurs comptent.
- **Thème sombre de Windows** : fixer soi-même fond ET texte (Qt : Fusion + `QPalette` claire + QSS `background` et `color` sur chaque widget) ; vérifier chaque écran, dialogue, popup en mode sombre avant de livrer.

## Vidéo et 3D

- Vidéo/motion et modélisation 3D = Opus via `architecte` (jamais Sonnet pour modéliser). Détail : `~/.claude/docs/video_motion.md`.

## Worktrees et conversations

- Pas de `git worktree add` à la main (celui de l'app) ; worktree créé = supprimé en fin de tâche (`git worktree remove`, rien d'utile perdu), noté dans `SUIVI.md`. Écriture refusée = le dire, pas contourner.
- **Liste CUMULÉE à supprimer** dans `SUIVI.md` (conversations, worktrees, forks lancés dès leur rapport) ; en fin de tâche, un seul pop-up pour TOUT supprimer. Seule la MÈRE supprime ses forks ; le fork lui envoie `SendMessage` « fini, tu peux me supprimer ».
- **Quand quoi** : sous-agent = tâche bornée à sortie vérifiable ; fork = chantier moyen lié (renvoie un résumé) ; nouvelle conversation = chantier énorme et différent.
- **Une seule conversation active par chantier** : la suivante seulement après que la précédente a écrit `SUIVI.md` et dit « fini, supprimable » ; une conversation ne délègue pas à une autre.
- **`delete_session`** : vérifier avant qu'aucun agent ni tâche de fond ne tourne ; lister d'abord ; `session_ids` (liste) avec l'identifiant COMPLET ; « not found » = déjà supprimée ; « still has live work » → d'abord un tour (`send_message` « ok, aucun outil »), puis supprimer, sans boucle.

## Skills

- **Nouveau projet ou sujet** : utiliser les skills installés qui correspondent (ex. Qt : `qt-ui-design` ; textes : `ux-copy` ; relecture : `design-critique`, `accessibility-review`). Travail qui se répète ou tâche pointue mal maîtrisée : chercher un skill d'expert existant (vérifié), sinon en créer un et itérer.
- **Créer/modifier un skill, agent, hook ou règle** : une ligne (pourquoi, date, mesure) dans `docs/registre-config.md`, jamais le pourquoi dans le skill ou ici.
