# --- Synchronisation entre appareils : sync.js chargé avant l'appli, et un lien vers sa page de réglage ---
h=RA(h,'<html lang="fr"><head><meta charset="utf-8">','<html lang="fr"><head><meta charset="utf-8"><script src="sync.js"></script>')
h=RA(h,'<button id="rst">Restaurer un bilan</button>','<button id="rst">Restaurer un bilan</button> <a id="syl" href="synchro/">Synchronisation</a>')
