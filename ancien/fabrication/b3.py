import subprocess
s=open('shell.html').read().replace('@@',open('draw.js').read()+open('plan2.js').read())
i=s.rindex('<script>')+8;j=s.rindex('</script>')
open('a.js','w').write(s[i:j])
subprocess.run('npx esbuild a.js --target=safari11 --charset=utf8 --outfile=o.js',shell=True,check=True)
open('../cap/index.html','w').write(s[:i]+'\n'+open('o.js').read()+s[j:])
