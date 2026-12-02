# Hook UserPromptSubmit (13/11/2026, audit pipeline, lot 1 P2) : rappelle de supprimer les anciennes
# conversations listees dans la section « Conversations a supprimer » du SUIVI.md du dossier.
# Silence total (0 token) s'il n'y a aucun id local_... dans cette section.
# Ignore les ids marques « ne pas toucher » sur la meme ligne.
import json
import os
import re
import sys

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)

cwd = data.get("cwd") or os.getcwd()
for nom in ("SUIVI.md", os.path.join("docs", "SUIVI.md")):
    chemin = os.path.join(cwd, nom)
    if not os.path.isfile(chemin):
        continue
    try:
        texte = open(chemin, encoding="utf-8", errors="replace").read()
    except OSError:
        sys.exit(0)
    m = re.search(r"^#+[^\n]*onversations? [àa] supprimer[^\n]*\n(.*?)(?=^#+ |\Z)", texte, re.S | re.M | re.I)
    if not m:
        sys.exit(0)
    ids = []
    for ligne in m.group(1).splitlines():
        if re.search(r"ne pas (y )?toucher|aucune|ne pas supprimer", ligne, re.I):
            continue
        ids += re.findall(r"local_[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", ligne)
    ids = sorted(set(ids))
    if ids:
        msg = ("SUIVI.md > Conversations a supprimer : " + ", ".join(ids) +
               ". Si la ligne du SUIVI dit bien a supprimer (sinon ne touche a rien), supprime-les maintenant (UNE carte `delete_session`, ids complets ; 'not found' = deja faite ; "
               "'still working' = reessaie au tour suivant), sauf si l'utilisateur a dit de n'y pas toucher. Puis vide la ligne du SUIVI.")
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": msg}}))
    break
sys.exit(0)
