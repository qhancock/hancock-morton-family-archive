p=r'C:\Users\Quinn\HancockFamilyHistory\tools\fd_build.py'
s=open(p,encoding='utf-8').read()
lines=s.splitlines()
data_line=[l for l in lines if l.startswith('data={')][0]
lines=[l for l in lines if not l.startswith('data={')]
idx=max(i for i,l in enumerate(lines) if "era_map.get" in l)
lines.insert(idx+1, data_line)
open(p,'w',encoding='utf-8').write('\n'.join(lines)+'\n')
print('fixed order')
