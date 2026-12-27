# --- séance d'étirements complète, 20 min, élastique ou rien ---
p=RA(p,"let CUF='';\n",r"""let CUF='';
SETS.etirC=['eepa','chaa','chien','molm','ehan','leza','pinc','isco','pige','papi','fili','chio','sphi','tors','enfa'];
SEQ.etirC=['Étirements complets',['De la tête aux pieds, environ 20 minutes. Une seule fois, sans pause entre les postures.','L’élastique sert aux épaules et à la jambe au ciel ; sans élastique, prends une serviette ou une ceinture.','Respire lentement, tu dois pouvoir parler : un étirement ne fait jamais mal.']];
FAMS.filter(f=>f[0]==='Étirements et rouleau').forEach(f=>f[1].unshift('etirC'));
""")
open('plan9.js','w').write(p)
