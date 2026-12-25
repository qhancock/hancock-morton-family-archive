import urllib.request, os
out=r'C:\Users\Quinn\HancockFamilyHistory\site\assets\docs'
urls={
 'yad_gabriela_stern_page_of_testimony.jpg':'https://assets.yadvashem.org/image/upload/t_f_image/f_auto/q_auto/v1/remote_media/arch1_yadvashem/200005091159_384_7515/172.jpg',
 'yad_janka_schonberger_page_of_testimony.jpg':'https://assets.yadvashem.org/image/upload/t_f_image/f_auto/q_auto/v1/remote_media/arch1_yadvashem/NEW_APP/20090104_1557_452_8364/190.jpg',
 'yad_lajos_justus_page_of_testimony.jpg':'https://assets.yadvashem.org/image/upload/t_f_image/f_auto/q_auto/v1/remote_media/arch1_yadvashem/16031914_325_4452/117.jpg',
 'yad_friderica_justus_page_of_testimony.jpg':'https://assets.yadvashem.org/image/upload/t_f_image/f_auto/q_auto/v1/remote_media/arch1_yadvashem/16031914_325_4452/118.jpg',
 'yad_bandi_schonberger_page_of_testimony.jpg':'https://assets.yadvashem.org/image/upload/t_f_image/f_auto/q_auto/v1/remote_media/arch1_yadvashem/200006041357_269_7538/24.jpg',
}
for name,u in urls.items():
 req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
 data=urllib.request.urlopen(req,timeout=30).read()
 open(os.path.join(out,name),'wb').write(data); print(name,len(data),data[:4])
