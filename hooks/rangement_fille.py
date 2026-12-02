# Hook SessionStart (13/11/2026, audit pipeline, lot 1 P0/P1) : rangement d'une fille de PASSATION.
# N'agit que si un temoin ~/.claude/passations/<id_mere>.json existe, de type "passation",
# recent (< 15 min) et pas encore utilise. Sinon : silence total (0 token).
# Le temoin est ecrit par la mere juste avant start_session (voir skill passation).
import glob
import json
import os
import sys
import time

DOSSIER_TEMOINS = os.path.join(os.path.expanduser("~"), ".claude", "passations")
VALIDITE_S = 15 * 60

try:
    data = json.load(sys.stdin)
except Exception:
    data = {}

# Seulement un demarrage neuf (pas reprise / compaction / clear).
if data.get("source") not in (None, "", "startup"):
    sys.exit(0)

cwd = os.path.normcase(os.path.normpath(str(data.get("cwd") or "")))
meilleur = None
for chemin in glob.glob(os.path.join(DOSSIER_TEMOINS, "local_*.json")):
    try:
        age = time.time() - os.path.getmtime(chemin)
        if age > VALIDITE_S:
            continue
        with open(chemin, encoding="utf-8") as f:
            t = json.load(f)
        if t.get("type") != "passation" or t.get("utilise"):
            continue
        dossier = t.get("DOSSIER") or ""
        if dossier and cwd and os.path.normcase(os.path.normpath(dossier)) != cwd:
            continue
        if meilleur is None or age < meilleur[0]:
            meilleur = (age, chemin, t)
    except Exception:
        continue

if meilleur is None:
    sys.exit(0)

_, chemin, t = meilleur
mere = os.path.splitext(os.path.basename(chemin))[0]
groupe = t.get("GROUPE") or ""
etapes_groupe = (f"c) `move_sessions([\"self\"], group_id=\"{groupe}\")` puis `get_session(\"self\")` pour verifier le groupe"
                 if groupe else "c) pas de groupe connu : ne pas deviner, sauter")
msg = (
    f"RANGEMENT DE PASSATION (hook, temoin {chemin}). Avant de lire SUIVI.md : "
    "charge en un ToolSearch select:mcp__ccd_session_mgmt__get_session,mcp__ccd_session_mgmt__detach_session,"
    "mcp__ccd_sidebar__move_sessions,mcp__ccd_session_mgmt__delete_session ; "
    f"a) `get_session(\"self\")` : si `parentSessionId` == {mere} (id de la mere du temoin), c'est bien ta mere, note-le ; sinon ne supprime RIEN et fais un pop-up a l'utilisateur ; "
    f"b) `detach_session(\"self\")` ; {etapes_groupe} ; "
    f"d) supprime la mere : `delete_session(session_ids=[\"{mere}\"])` (id complet). "
    "'still working' / 'skipped' = reessaie une fois a la fin de ton 1er lot, sans boucler. "
    "Si le worktree de la mere est partage avec toi (detach refuse), ne supprime pas la mere : dis-le. "
    "Quand tout est fait, mets `\"utilise\": true` dans le temoin (ou supprime-le). Ne supprime AUCUNE autre conversation. "
    "Termine ton 1er rapport par « rangee : oui/non, groupe X, mere supprimee : oui/non »."
)
print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": msg}}))
sys.exit(0)
