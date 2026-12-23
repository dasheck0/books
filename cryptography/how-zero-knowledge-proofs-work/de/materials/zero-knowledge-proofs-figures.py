from pathlib import Path
import math,subprocess,tempfile
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as met
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
for name,idx in [('B',2),('F',7),('M',5)]:
 met.registerFont(TTFont(name,'/System/Library/Fonts/Avenir Next.ttc',subfontIndex=idx))
out=Path(__file__).resolve().parent/'figures'
workspace=tempfile.TemporaryDirectory()
tmp=Path(workspace.name)
paper='#fffcf8'; pale='#fbece5'; blush='#f5c8bc'; peach='#F0A898'; orange='#e2725b'; red='#a84e3a'; rust='#823927'; ink='#2b2220'; muted='#66534D'; rule='#E4CDC2'; blue='#345c7a';green='#28675B'
colors=[red,blue,green]
def box(x,y,w,h,co=pale,r=3):
 c.setFillColor(HexColor(co));c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=0)
def start(n,h):
 global c,H,filename
 H=h;filename=n;c=canvas.Canvas(str(tmp/(n+'.pdf')),pagesize=(368,H))
 box(0,0,368,H,paper,0)
def save():
 c.showPage();c.save()
 subprocess.run(['pdftoppm','-png','-r','288','-singlefile',str(tmp/(filename+'.pdf')),str(out/('zero-knowledge-proofs-'+filename))],check=True)
def txt(x,y,s,fs=10,col=ink,font='B',a='l',w=368):
 s=str(s)
 width=met.stringWidth(s,font,fs)
 if width>w:print(filename,'SCALE',s,round(fs*w/width,2));fs=fs*w/width;width=w
 left=x-(0 if a=='l' else width/2 if a=='m' else width)
 assert left>=-0.1 and left+width<=368.2,(s,left,width)
 c.setFont(font,fs);c.setFillColor(HexColor(col));c.drawString(left,H-y-.34*fs,s)
def mid(x,y,s,fs=10,col=ink,font='B',w=368):txt(x,y,s,fs,col,font,'m',w)
def line(x,y,x1,y1,col=rule,stroke=1,dash=False):
 c.setLineWidth(stroke);c.setStrokeColor(HexColor(col));c.setDash([3,3] if dash else []);c.line(x,H-y,x1,H-y1);c.setDash([])
def arrow(x,y,x1,y1,col=red,stroke=1.2):
 line(x,y,x1,y1,col,stroke)
 angle=math.atan2(y1-y,x1-x)
 for d in (-.53,.53):line(x1,y1,x1-5*math.cos(angle+d),y1-5*math.sin(angle+d),col,stroke)
def dot(x,y,r,co,s='',fs=10,fg=paper):
 c.setFillColor(HexColor(co));c.circle(x,H-y,r,fill=1,stroke=0)
 if s!='':mid(x,y,s,fs,fg)
def label(x,y,w,s,bg=pale,fg=ink,h=26,fs=10):
 box(x,y,w,h,bg);mid(x+w/2,y+h/2,s,fs,fg,'B',w-8)
def table(xpos,titles,rows,w=368,dy=30):
 start(tag,len(rows)*dy+33)
 for i,(x,t) in enumerate(zip(xpos,titles)):
  txt(x,12,t,9.3,rust,'B','l',(xpos+[368])[i+1]-x-4)
 line(0,25,w,25,red)
 for j,row in enumerate(rows):
  y=25+(j+.5)*dy
  if not j%2:box(0,y-dy/2+.5,368,dy-1,pale,0)
  for i,s in enumerate(row):
   txt(xpos[i],y,s,10,ink,'B' if not i else 'M','l',(xpos+[368])[i+1]-xpos[i]-4)
 save()
def graph(x,y,w,diag=False,cols=None,bad=False):
 p=[(x,y),(x+w,y),(x+w,y+w),(x,y+w)]
 for i,j in [(0,1),(1,2),(2,3),(3,0)]+([(1,3),(0,2)] if diag else []):
  a,b=p[i];d,e=p[j]
  line(a,b,d,e,orange if bad and i==0 and j==2 else muted,2.4 if bad and i==0 and j==2 else 1.3)
 for i,(a,b) in enumerate(p):
  dot(a,b,13,ink if cols==None else colors[cols[i]],'ABCD'[i],11)
start('receipts',136)
for i,x in enumerate((0,189)):
 box(x,3,179,128,pale);box(x,3,179,3,red,0)
 txt(x+12,21,'EINGANG   /   '+('NORD' if not i else 'SÜD'),9,red)
 txt(x+12,46,'Samstag',17)
 line(x+12,64,x+166,64)
 txt(x+12,81,'Beweisdatei',9.6,muted,'M');txt(x+167,81,['P–73','P–91'][i],10,ink,'B','r')
 dot(x+18,108,5,green);txt(x+30,108,'Nachweis gültig',10,green)
save()
start('relation',128)
label(0,10,119,'x   ·   Rätsel',blush)
label(0,85,119,'w   ·   Lösung',ink,paper)
for u in (23,98):arrow(120,u,164,61)
label(167,45,91,'R   ·   Regel',red,paper,32)
arrow(260,61,291,61);label(294,45,74,'Ja / Nein',pale,ink,32)
mid(60,47,'öffentlich',9.4,muted,'M');mid(60,73,'privat',9.4,muted,'M')
save()
start('square',149)
mid(62,11,'Konflikte');graph(23,43,78)
for i,name in enumerate(['Kurs','Plan I','Plan II']):mid(178+73*i,11,name,10,red)
for j,row in enumerate([('A',9,9),('B',12,12),('C',9,15),('D',12,12)]):
 y=39+27*j
 if j==2:box(145,y-13,220,26,pale)
 for i,v in enumerate(row):mid(178+73*i,y,v,11,red if j==2 else ink)
line(145,24,365,24,red);save()
start('rename',133)
for i,name in enumerate(['Uhrzeit','Runde 1','Runde 2']):mid([43,165,305][i],11,name,10)
for j in range(3):
 y=29+j*34
 label(0,y,86,['9 Uhr','12 Uhr','15 Uhr'][j])
 for x,k in [(108,j),(248,(j+1)%3)]:label(x,y,115,['K  ·  Kupfer','B  ·  Blau','G  ·  Grün'][k],colors[k],paper)
save()
start('six',158)
for i,(x,name) in enumerate([(39,'Alle vier Paare passen'),(229,'Ein Paar kollidiert')]):
 mid(x+45,12,name,10.5);graph(x,43,90,i==1,[0,1,0,2],i==1)
 if i==1:dot(x+45,88,9,red,'!',11)
save()
start('odds',174)
for k in [0,25,50,75,100]:
 y=144-1.19*k;line(34,y,361,y,rule,.65);txt(30,y,str(k)+' %',8.4,muted,'M','r')
x=lambda n:35+8*n
y=lambda n:144-119*(5/6)**n
for n in range(40):line(x(n),y(n),x(n+1),y(n+1),red,1.9)
for n in [0,10,20,30,40]:mid(x(n),155,n,8.5,muted)
for n,s,g in [(10,'16,15 %',94),(20,'2,61 %',109),(38,'0,098 %',91)]:
 line(x(n),g+8,x(n),y(n),muted,.65,True);dot(x(n),y(n),3.1,red);mid(x(n),g,s,9.6,red)
txt(1,8,'Anteil ohne entdeckten Konflikt',9.5);mid(194,167,'Zahl der Runden',8.6)
save()
start('pairs',104)
for i,(a,b) in enumerate([(0,1),(1,2),(2,0),(1,0),(2,1),(0,2)]):
 x=2+(i%3)*124;y=3+(i//3)*41
 box(x,y,114,37,pale)
 for j,v in enumerate((a,b)):dot(x+36+42*j,y+18.5,13,colors[v],'KBG'[v])
mid(184,94,'K = Kupfer      B = Blau      G = Grün',9.6,muted,'M');save()
tag='switches'
table([7,117,220,289],['Auswahl','a    b    c    d','Anzahl','Summe'],[['Brille, Fräszeit','1    0    0    1','2','12 €'],['Holz, Farbe','0    1    1    0','2','12 €']])
start('wires',142)
for j,s in enumerate(['Brille','Holz','Farbe','Fräszeit']):
 x=41+j*95
 mid(x,10,s);dot(x,35,13,ink,'abcd'[j]);line(x,48,x,75,red,1)
 dot(x,65,2.4,red);line(x,65,86,94,red,.9)
 line(x,75,280,94,muted,.9);dot(x,75,2.4,muted)
label(0,95,172,'a + b + c + d = 2',pale,ink,28,11)
label(193,95,175,'3a + 5b + 7c + 9d = 12',ink,paper,28,11)
mid(184,134,'Jeder Eingang darf nur 0 oder 1 sein.',9,muted,'M');save()
start('poly',163)
x=lambda n:22+n*65
y=lambda f:133-f*18
f=lambda t:(t-1)*(t-2)/2
box(10,9,224,132,pale)
for n in [0,1,3,6]:
 line(16,y(n),361,y(n),rule,.7);mid(5,y(n),n,8.8)
for i in range(200):line(x(i/40),y(f(i/40)),x((i+1)/40),y(f((i+1)/40)),red,1.6)
for i in range(6):
 dot(x(i),y(f(i)),3.3,ink if i<4 else red)
 mid(x(i),151,i,10)
txt(28,23,'Tabellenzeilen',10,rust);txt(243,23,'Weitere Werte',9.4,rust)
save()
start('check',124)
for x,t,s,u in [(0,'Linke Seite','3 · (3 − 1)','3 · 2'),(190,'Rechte Seite','13 · 24','13 · 7')]:
 mid(x+89,11,t,10)
 label(x,26,178,s,pale,ink,26,12)
 mid(x+89,69,u,12,red)
 arrow(x+89,81,184,99)
label(116,96,136,'Rest 6',ink,paper,24,10.5);save()
start('transcript',155)
for u,t in [(0,'Im Gespräch'),(82,'Als nichtinteraktiver Nachweis')]:
 txt(0,u+10,t,10)
 for i,(x,w,s) in enumerate([(0,90,'Festlegung'),(110,146,'Zufallsfrage des Prüfers' if u==0 else 'Frage aus dem Verlauf'),(277,91,'Antwort')]):
  label(x,u+26,w,s,red if i==1 else pale,paper if i==1 else ink,30)
 arrow(92,u+41,107,u+41);arrow(258,u+41,274,u+41)
mid(183,148,'Beide Seiten berechnen dieselbe Frage.',9,muted,'M');save()
tag='roles'
table([5,90,248],['Rolle','Ausgangspunkt','Ziel'],[['Verifier','Aussage und Beweis','Entscheidung'],['Simulator','Modell der Prüfung','Vergleichbare Sicht'],['Extractor','Zugang zum Prover','Passender Witness']])
start('setup',173)
for i,(a,b,q) in enumerate([('Groth16','Gemeinsame Phase','Je Schaltung'),('PLONK','Universelle Parameter','A oder B'),('STARK','Öffentliche Vorgaben','A oder B')]):
 y=7+55*i;txt(0,y+19,a,10);label(72,y+3,126,b,pale,ink,32,9.4)
 if i==0:
  for j in [0,1]:
   yy=y-4+24*j;arrow(199,y+19,225,yy+11)
   label(229,yy,138,'Vorbereitung '+['A','B'][j],red,paper,22,9.5)
 else:
  arrow(200,y+19,224,y+19)
  label(229,y+3,138,q,ink,paper,32,10)
 if i<2:line(0,y+47,367,y+47)
mid(184,167,'A und B bezeichnen zwei verschiedene Schaltungen.',9,muted,'M');save()
start('tree',177)
xs=[[184],[92,276],[46,138,230,322],[23+46*i for i in range(8)]]
ys=[16,60,103,145]
for j in range(1,4):
 for i,xx in enumerate(xs[j]):line(xx,ys[j],xs[j-1][i//2],ys[j-1],red if (j,i) in [(1,0),(2,1),(3,2)] else rule,1.8)
for j,row in enumerate(xs):
 for i,xx in enumerate(row):
  s=[['Wurzel'],['A – D','E – H'],['AB','CD','EF','GH'],list('ABCDEFGH')][j][i]
  take=(j,i) in [(1,1),(2,0),(3,3)]
  active=(j,i) in [(0,0),(1,0),(2,1),(3,2)]
  w=[77,58,43,32][j]
  label(xx-w/2,ys[j]-11,w,s,ink if take else red if active else pale,paper if active or take else muted,22,9.6)
dot(55,170,4,red);txt(65,170,'Weg von C',9);dot(201,170,4,ink);txt(211,170,'Benötigte Nachbarn',9);save()
tag='marks'
table([5,103,194,298],['Zugang','Anlass','Nachricht','Marke'],[['Ada','Winter','Samstag','K4F'],['Ada','Winter','Sonntag','K4F'],['Ada','Sommer','Samstag','R8T'],['Ben','Winter','Samstag','Q2M']])
tag='ledger'
table([5,78,144,211,284],['Beweis','Liste','Anlass','Wahl','Marke'],[['P–73','W7','Winter','Samstag','K4F'],['P–91','W7','Winter','Samstag','K4F']])
start('age',149)
for i,(s,t,q,sub) in enumerate([('Ausweis','Datum, Name, Foto','04.10.2005 …','Dokument zeigen'),('Auswahl','Bestätigtes Feld','18+','Feld vorlegen'),('Vergleich','Bestätigtes Datum','Ja','Stichtag prüfen')]):
 x=126*i
 mid(x+58,12,s);label(x,29,116,t,pale,ink,30,9.2)
 mid(x+58,78,sub,9,muted,'M');arrow(x+58,89,x+58,106)
 label(x,110,116,q,ink if i==0 else red,paper,29,11)
save()
start('money',146)
for x,t in [(0,'Private Rechnung'),(193,'Öffentliche Prüfung')]:txt(x,11,t,10.6)
for i,(a,b) in enumerate([('7 + 5','Zwei Verbrauchsmarken'),('9 + 2','Zwei neue Festlegungen'),('1','Öffentliche Gebühr'),('12 = 12','Gültigkeitsnachweis')]):
 y=26+30*i
 label(0,y,168,a,ink if i==3 else pale,paper if i==3 else ink,24,11)
 label(192,y,176,b,red if i==3 else pale,paper if i==3 else ink,24,9.6)
 for x,s in [(8,['Eingang','Ausgang','Gebühr','Bilanz'][i])]:txt(x,y+12,s,8.2,paper if i==3 else muted,'M')
save()
start('rollup',145)
label(0,6,79,'Alt',ink,paper)
arrow(81,19,109,19);label(112,6,146,'Stapel ausführen',pale)
arrow(260,19,286,19);label(289,6,79,'Neu',ink,paper)
for x in [39,184,329]:arrow(x,34,x,67)
label(0,69,368,'Ausgangswert, Nachweis und Ergebnis prüfen',red,paper,28)
txt(1,123,'Für später',9.4);label(80,109,147,'Verfügbare Daten',pale);arrow(230,122,249,122);label(252,109,116,'Rekonstruktion',pale);save()
start('race',195)
for x,s in [(77,'Nord'),(290,'Süd')]:
 mid(x,11,s,10.6)
 for i,v in enumerate(['K4F schon da?','Nein','Stimme schreiben','Marke vermerken']):
  y=27+i*40
  label(x-76,y,152,v,red if i==2 else pale,paper if i==2 else ink,26,10)
  if i<3:arrow(x,y+28,x,y+38)
line(184,32,184,171,rule,1)
for i in range(4):dot(184,40+40*i,9,ink,str(i+1),8.6)
mid(184,187,'Zeit läuft von oben nach unten.',9,muted,'M');save()
tag='decision'
table([6,224],['Was soll möglich sein?','Ein passender Baustein'],[['Einen bestätigten Wert vorlegen','Signierte Bescheinigung'],['Eine private Bedingung belegen','Zero-Knowledge-Beweis'],['Doppelte Teilnahme erkennen','Marke und Speicherregel'],['Eine Nachricht geheim zustellen','Verschlüsselung']])
