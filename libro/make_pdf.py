"""Arma los libros: python3 make_pdf.py 1|2|3|guia  (6°-7°, 8°-9°, 10°-11° y guía del docente)."""
import subprocess, json, re, os, sys
from pypdf import PdfReader, PdfWriter
D=os.path.dirname(os.path.abspath(__file__)); B=os.path.join(D,'book'); os.makedirs(B,exist_ok=True)
T=sys.argv[1]
if T=='guia':
    subprocess.run(['python3','guia_docente.py'],check=True,cwd=D)
    subprocess.run(['node','render.js',B,'body'],check=True,cwd=D,env={**os.environ,'GRADOS':'· Guía del docente'})
    w=PdfWriter(clone_from=os.path.join(B,'body.pdf')); w.add_metadata({'/Title':'Banco Arduino – Guía del docente','/Author':'Ing. Jair Murillo'})
    w.write(os.path.join(B,'Guia-Docente-Respuestas.pdf')); print(len(w.pages),'páginas'); sys.exit()
GR={'1':'6° y 7°','2':'8° y 9°','3':'10° y 11°'}[T]; ENV={**os.environ,'TOMO':T,'GRADOS':'grados '+GR}
def run(*a): subprocess.run(a,check=True,cwd=D,env=ENV)
run('python3','build_book.py')
run('node','render.js',B,'body')
r=PdfReader(os.path.join(B,'body.pdf')); pages={}
for n,pg in enumerate(r.pages,1):
    for k in re.findall(r'QZ(\w+?)QZ', pg.extract_text() or ''): pages.setdefault(k,n)
print('marcas',len(pages),'paginas',len(r.pages))
json.dump(pages,open(os.path.join(D,f'paginas_{T}.json'),'w'))
run('python3','build_book.py',f'paginas_{T}.json')
run('node','render.js',B,'cover,body,back')
w=PdfWriter()
for f in ['cover','body','back']: w.append(os.path.join(B,f+'.pdf'))
w.add_metadata({'/Title':f'Banco Arduino – Talleres para los grados {GR}','/Author':'Ing. Jair Murillo'})
out=os.path.join(B,{'1':'Talleres-Arduino-6-7.pdf','2':'Talleres-Arduino-8-9.pdf','3':'Talleres-Arduino-10-11.pdf'}[T]); w.write(out)
print('listo',out,len(w.pages),'páginas',os.path.getsize(out)//1024,'KB')
