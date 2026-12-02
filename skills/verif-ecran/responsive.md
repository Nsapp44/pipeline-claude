# Vérification responsive (site web)

1. Serveur local lancé (`astro dev` / Docker). Ouvrir la page dans le navigateur intégré (`navigate`).
2. Pour chaque taille : `resize_window` preset `mobile` (375x812), `tablet` (768x1024), `desktop` (et 1440x900 custom si la mise en page a un `max-width`).
3. À chaque taille, recharger puis :
   - `javascript_exec` : `({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth})` : `sw` doit égaler `cw` (aucun scroll horizontal).
   - `scrollIntoView` sur l'élément modifié, puis capture (`scale` 0.5-0.6).
4. Regarder : texte coupé, chevauchements, boutons < 44 px de haut sur mobile, images qui débordent, états vides / erreur, îlots React hydratés (cliquer un bouton).
5. Thème sombre de Windows : le site fixe ses propres couleurs ; `resize_window` avec `colorScheme: "dark"` pour vérifier qu'aucun fond/texte ne reste « par défaut ».
6. Animations : celles du site (entrée `translateY(6px)` 0,5 s), avec respect de `prefers-reduced-motion`.
7. Toujours remettre `resize_window` preset `desktop` à la fin.

Rapport : une ligne par taille (OK / problème), captures montrées à l'utilisateur. Plus de 2-3 captures : agent `testeur`.
Piège : une capture prise pendant l'animation d'entrée paraît vide ; attendre 1 s ou scroller.
