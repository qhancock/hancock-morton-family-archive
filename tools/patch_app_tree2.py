p=r'C:\Users\Quinn\HancockFamilyHistory\site\src\app.js'
s=open(p,encoding='utf-8').read()
s=s.replace("const arc = parseFloat(g.getAttribute('data-arc') || '0');","const arc = Math.abs(parseFloat(g.getAttribute('data-arc') || '0'));")
s=s.replace("TREE.mode === 'fan' ? 0.92 : 0.9, TREE.mode === 'fan' ? 0.5 : 0.5","TREE.mode === 'fan' ? 0.89 : 0.9, TREE.mode === 'fan' ? 0.47 : 0.5")
s=s.replace("TREE.mode === 'fan' ? 0.6 : 0.5","TREE.mode === 'fan' ? 0.48 : 0.5")
open(p,'w',encoding='utf-8').write(s)
print('patched abs arc and margins')
