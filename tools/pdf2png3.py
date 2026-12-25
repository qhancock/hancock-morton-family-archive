import fitz
p=r'C:\Users\Quinn\HancockFamilyHistory\site\assets\docs\hancock_justus_marriage_1956.pdf'
d=fitz.open(p); print('pages',len(d));
for i,pg in enumerate(d[:2]):
 pix=pg.get_pixmap(matrix=fitz.Matrix(2.2,2.2)); out=fr'C:\Users\Quinn\HancockFamilyHistory\site\assets\docs\hancock_justus_marriage_1956_p{i+1}.png'; pix.save(out); print(i,pix.width,pix.height)
