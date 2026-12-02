# Hook PreCompact (13/11/2026, audit pipeline, lot 2 M3) : consigne ajoutee au resume de compaction pour que les
# methodes de reference du chantier (scripts, commandes exactes) survivent. Sortie standard = consigne de compaction.
import sys

sys.stdout.write(
    "Dans le resume, garde TEXTUELLEMENT : la liste des scripts et commandes exactes du chantier "
    "(chemin du script, commande, quand l'utiliser), la section Methodes de reference du SUIVI.md si elle existe, "
    "et le chemin de SUIVI.md. Ne dis jamais qu'un script est a ecrire sans avoir liste le dossier d'outils.\n")
sys.exit(0)
