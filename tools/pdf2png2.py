import fitz
p=r'C:\Users\Quinn\HancockFamilyHistory\site\assets\docs\violet_m_hancock_death_certificate_1968.pdf'
d=fitz.open(p); pg=d[0]; pix=pg.get_pixmap(matrix=fitz.Matrix(2.2,2.2)); pix.save(r'C:\Users\Quinn\HancockFamilyHistory\site\assets\docs\violet_m_hancock_death_certificate_1968.png'); print(pix.width,pix.height)
