cat draw.js var.js > /dev/null
python3 - <<'P'
s=open('draw.js').read();s=s[:s.index("const SETS={")]
s=s.replace("const bag=p.bag?pl(","const bag=p.bag&&w?`<rect x=\"${n[0]-6}\" y=\"${n[1]+6}\" width=\"12\" height=\"15\" rx=\"3\" fill=\"var(--bag)\"/>`:p.bag?pl(").replace("'var(--bag)',7):'';","'var(--bag)',p.bag>1?11:7):'';")
s=s.replace("leg(lB,p.B,!w)+bag+torso+leg(lA","leg(lB,p.B,!w)+(w?'':bag)+torso+(w?bag:'')+leg(lA")
open('draw7.js','w').write(s+open('var.js').read())
P
python3 b7.py && python3 b8.py 2>&1 | grep -i error
rm -f /tmp/s*.png
python3 t8.py 2>&1 | grep -v -i "agent\|allowed\|host\|README\|fonts.goo"
cd /tmp; montage s01.png s02.png s03.png s04.png s05.png s06.png s07.png -tile 7x1 -geometry +6+0 -gravity north -background red m1.png
montage s08.png s09.png s10.png s11.png s13.png s14.png s15.png s16.png -tile 8x1 -geometry +6+0 -gravity north -background red m2.png
