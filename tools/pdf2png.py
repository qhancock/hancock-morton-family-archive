import fitz
p=r'C:\Users\Quinn\HancockFamilyHistory\site\assets\docs\sidney_a_hancock_death_certificate_1974.pdf'
d=fitz.open(p)
pg=d[0]
pix=pg.get_pixmap(matrix=fitz.Matrix(2.2,2.2))
out=r'C:\Users\Quinn\HancockFamilyHistory\site\assets\docs\sidney_a_hancock_death_certificate_1974.png'
pix.save(out)
print(pg.rect, pix.width,pix.height)
print(pg.get_text()[:1200])
