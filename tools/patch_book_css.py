p=r'C:\Users\Quinn\HancockFamilyHistory\site\src\book.css'
s=open(p,encoding='utf-8').read()
s=s.replace('.book-chapter.is-cover{break-before:auto; page-break-before:auto; padding-top:4mm}','.book-chapter.is-cover{break-before:auto; page-break-before:auto; padding-top:1mm}')
s=s.replace('.b-cover .b-figure.is-cover img{max-height:96mm; object-fit:cover}','.b-cover .b-figure.is-cover img{max-height:76mm; object-fit:cover}')
s=s.replace('.b-cover .b-figure{margin:5mm 0 7mm}','.b-cover .b-figure{margin:3mm 0 4mm}')
s=s.replace('.b-cover-letter{font-size:13.5pt; line-height:1.42}','.b-cover-letter{font-size:12.2pt; line-height:1.36}')
s=s.replace('.b-cover-quote{font-size:20pt; margin-top:8mm}','.b-cover-quote{font-size:17pt; margin-top:4mm; padding:9px 0}')
open(p,'w',encoding='utf-8').write(s)
print('patched book css cover')
