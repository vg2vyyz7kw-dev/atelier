# --- onglet Dessin : on retire les petits schémas dessinés, jugés laids ---
p=RA(p,"<p class=\"dco\">${x[5]}</p>${DSK[x[1]]}<ol class=\"dst\">","<p class=\"dco\">${x[5]}</p><ol class=\"dst\">")
open('plan9.js','w').write(p)
