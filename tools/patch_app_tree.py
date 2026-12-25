p=r'C:\Users\Quinn\HancockFamilyHistory\site\src\app.js'
s=open(p,encoding='utf-8').read()
s=s.replace("const show = (arc * k >= 42) && (fs * k >= 7.5);","const show = (arc * k >= 26) && (fs * k >= 5.0);")
s=s.replace("const fs = g === 1 ? 18 : g === 2 ? 15 : g === 3 ? 13 : g === 4 ? 11.5 : 10.5;","const fs = g === 1 ? 21 : g === 2 ? 17 : g === 3 ? 14.5 : g === 4 ? 12.5 : 11;")
s=s.replace("TREE.mode === 'fan' ? 0.58 : 0.5","TREE.mode === 'fan' ? 0.5 : 0.5")
s=s.replace("TREE.mode === 'fan' ? 0.6 : 0.5","TREE.mode === 'fan' ? 0.5 : 0.5")
open(p,'w',encoding='utf-8').write(s)
print('patched app tree labels/position')
