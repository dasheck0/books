from pathlib import Path
import math,os,subprocess
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as met
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
for name,idx in [('B',2),('F',7),('M',5)]:
 met.registerFont(TTFont(name,'/System/Library/Fonts/Avenir Next.ttc',subfontIndex=idx))
import tempfile
out=Path(__file__).resolve().parent/'figures'
out.mkdir(parents=True,exist_ok=True)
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
 subprocess.run(['pdftoppm','-png','-r','288','-singlefile',str(tmp/(filename+'.pdf')),str(out/('knowledge-graphs-'+filename))],check=True)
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
def tab(name,widths,head,rows):
 global tag
 tag=name
 table(widths,head.split('|'),[r.split('|') for r in rows],dy=30)
def cap(x,y,s,w=116):mid(x,y,s,10,ink,'B',w)
def flow(name,rows,head=None):
 off=25 if head else 0
 start(name,len(rows)*43+off+1)
 if head:
  for i,t in enumerate(head):cap([51,184,317][i],10,t,101)
 for i,row in enumerate(rows):
  y=off+7+43*i
  for j,t in enumerate(row):
   x=[0,133,266][j];label(x,y,102,t,[ink,pale,red if i%2==0 else blue][j],ink if j==1 else paper,29,9.8)
   if j:arrow(x-27,y+14,x-5,y+14)
 save()
flow('code',[['427','Anzeige füllt auf','0427'],['427','Druck übernimmt','427']],['Nachricht','Verarbeitung','Sichtbarer Code'])
tab('three',[5,109,245],'Ort|Frage|Wirkung',['AGENTS.md|Wann nachsehen?|Suche auslösen','ADR-8|Warum vier Stellen?|Entscheidung finden','Vertragstest|Was kommt an?|Abweichung sehen'])
start('direction',105)
for j in range(2):
 y=9+52*j
 label(0,y,95,'printer',ink,paper,34,11)
 label(273,y,95,'ready.v1',red,paper,34,11)
 cap(184,y+6,['READS','Nachricht zum Leser'][j],155)
 if j:arrow(266,y+23,102,y+23,blue,1.8)
 else:arrow(102,y+23,266,y+23,red,1.8)
save()
start('network',225)
for x,t,rel in [(6,'ADR-8','EXPLAINS'),(139,'desk','PRODUCES'),(272,'R7.v2','APPLIES_TO')]:
 label(x,4,90,t,ink if x==139 else pale,paper if x==139 else ink)
 tx=184+(x-139)*.24
 arrow(x+45,31,tx,78)
 mid(x+45+(139-x)*.12,59,rel,7.8,muted,'B',94) if x!=139 else None
box(146,46,76,15,paper,0);mid(184,53,'PRODUCES',8,muted)
label(135,79,98,'ready.v1',red,paper,31,12)
for i,(a,b) in enumerate([('screen','display.test'),('printer','slip.test')]):
 x=27+204*i
 arrow(x+55,148,160+48*i,111)
 mid(x+53,124,'READS',8,muted)
 label(x,148,110,a,blue,paper)
 arrow(x+55,175,x+55,196)
 txt(x+62,185,'CHECKED_BY',8,muted)
 label(x,197,110,b)
save()
tab('identity',[4,101,207],'Raum|Lokale ID|Gegenstand',['Nord|ADR-8|Format des Abholcodes','Park|ADR-8|Zeitfenster für den Eintritt','Gemeinsam|R7.v2|Kompatibilität der Leser'])
flow('install',[['Innenstadt','ab Montag','Software 2'],['Außenbezirke','ab Freitag','Software 2']],['Region','Aktivierung','Programmstand'])
tab('left',[4,133,250],'Leser im Register|Test zwingend|Test optional',['screen|display.test|display.test','printer|Zeile entfällt|Zeile mit NULL'])
start('growth',164)
for i,t in enumerate(['Frei in alle Richtungen','Nur der gewählte Pfad']):mid(90+188*i,13,t,10,ink)
for i in range(5):
 y=36+i*27
 txt(0,y,str(i),9,muted)
 box(16,y-7,124,14,pale,1)
 box(16,y-7,max(1.3,124*6**i/1296),14,red,1)
 txt(178,y,f'{6**i:,}'.replace(',','.'),10,ink,'B','r')
line(192,28,192,156)
for i,t in enumerate(['1 Vertrag','2 Leser','2 Testverweise']):
 label(218,29+i*48,135,t,blue if i==1 else pale,paper if i==1 else ink)
 if i<2:arrow(285,57+i*48,285,73+i*48)
save()
start('clocks',152)
for i,t in enumerate(['Mo','Di','Mi','Do','Fr']):
 x=100+61*i
 mid(x,11,t,10,ink)
 line(x,22,x,123,rule,.8,True)
for y,t,x,co in [(48,'Stilllegung',100,red),(99,'Erfasst',283,blue)]:
 txt(0,y,t,10,ink)
 arrow(83,y,362,y,muted)
 box(x,y-4,350-x,8,co,2);dot(x,y,6,co)
line(222,22,222,127,ink,1.3,True);mid(222,140,'Prüfung am Mittwoch',10,ink)
save()
tab('matrix',[4,115,240],'Erzeuger|Alter Leser|Neuer Leser',['Alt|Bisheriger Betrieb|Gespeicherte Altlast','Neu|Gerät ohne Update|Zielzustand'])
start('layers',160)
label(3,5,228,'R7.v2  ·  Getrennte Auslieferung',red,paper)
label(247,5,120,'R2.v1  ·  Gemeinsam',blue,paper)
for i,(t,b,a) in enumerate([('Nord','ready.v1','ADR-8 · Code'),('Park','entry.v2','ADR-8 · Zeit'),('Atelier','quote','ADR-2 · Cent')]):
 x=126*i
 arrow([85,154,307][i],32,x+58,62)
 box(x,64,116,88,pale);cap(x+58,80,t);label(x+7,93,102,b,ink,paper,24);mid(x+58,135,a,9.8,rust)
save()
flow('review',[['Geräteexport','Schema prüfen','Deklaration'],['Gespräch','Beleg vorlegen','Offene Frage']],['Quelle','Verarbeitung','Zulässige Aussage'])
tab('versions',[5,78,225],'Stand|Gemeldete Leser|Aussage',['n17|screen|Geräteliste fehlt','n18|screen und printer|Register vollständig','n19|screen und mailer|Register vollständig'])
start('swap',160)
for y,t in [(34,'Aufbau'),(77,'Anfrage A'),(120,'Anfrage B')]:
 txt(0,y,t,10,ink)
 line(79,y,356,y,rule,1.2)
label(85,21,130,'n19 vorbereiten',pale)
label(141,64,148,'liest weiter n18',blue,paper)
label(235,107,117,'liest n19',red,paper)
line(221,8,221,136,rust,1.3,True);mid(221,148,'Freigabe von n19',10,rust)
save()
tab('search',[4,163,269],'Einstieg|Verfahren|Erster Treffer',['ready.v1|Exakter Name|Fundstelle','Führende Null|Volltext|Abschnitt','Kasten öffnet nicht|Vektorähnlichkeit|Ähnlicher Fall','Test eines Lesers|Graphmuster|Prüfpfad','Was ist zu tun?|RAG mit Belegen|Vorschlag'])
start('cos',192)
for x in range(6):
 line(33+x*42,20,33+x*42,156,rule,.7);mid(33+x*42,170,str(x),9,muted)
for i in range(4):
 y=156-i*42;line(33,y,243,y,rule,.7);txt(18,y,str(i),9,muted)
for x,y,t,co in [(4,3,'A',red),(1,2,'B',blue),(1,0,'F',ink)]:
 a,b=33+x*42,156-y*42
 arrow(33,156,a,b,co,2);dot(a,b,3.8,co);txt(a+7,b-8,t,10.5,co)
for i,(a,b,co) in enumerate([('A  ·  (4, 3)','0,800',red),('B  ·  (1, 2)','0,447',blue),('F  ·  (1, 0)','Frage',ink)]):
 txt(271,28+56*i,a,11,co);txt(271,46+56*i,b,10,muted)
save()
tab('run',[4,119,216],'Auftrag|Ergebnis|Aktive Sicht',['Aufbau n17|published|n17 · ein Leser','Abruf n18|stale|n17 · unverändert','Aufbau n18|published|n18 · zwei Leser','Aufbau n18|unchanged|n18 · zwei Leser'])
start('mcp',213)
label(0,0,100,'OpenCode',ink,paper)
label(268,0,100,'memory',red,paper)
line(50,27,50,207,rule);line(318,27,318,207,rule)
for i,t in enumerate(['initialize','Version und Fähigkeiten','notifications/initialized','tools/list','Werkzeugbeschreibung','tools/call','Ergebnis mit Fundstellen']):
 y=43+i*26
 if i in (1,4,6):arrow(318,y,50,y,blue)
 else:arrow(50,y,318,y,red)
 w=met.stringWidth(t,'B',9)+16;box(184-w/2,y-9,w,18,paper);mid(184,y,t,9,ink)
save()
flow('stack',[['Paseo-Daemon','OpenCode','server.ts'],['server.ts','Lesetransaktion','nord.sqlite']],['Prozess','Nächster Schritt','Ziel'])
tab('funnel',[5,147],'Beobachtung|Was damit belegt ist',['Eintrag geladen|Konfiguration wurde gefunden','memory connected|Verbindung steht','tools/call mit Antwort|Werkzeug wurde tatsächlich gefragt','Geänderter Prüfplan|Information hatte eine erkennbare Folge'])
flow('overlay',[['n18','A blendet aus','screen'],['n18','B behält beide','screen + printer']],['Basis','Arbeitskopie','Sichtbare Leser'])
start('publish',130)
label(104,1,160,'Gemeinsam  ·  R7.v2',ink,paper,30)
for i,(t,r) in enumerate([('Nord','ready.v1'),('Park','entry.v2')]):
 x=i*193;arrow(145+i*78,33,x+87,62,red);box(x,64,175,63,pale)
 cap(x+87,78,t);label(x+9,93,67,'R7.v2',red,paper);arrow(x+79,106,x+94,106);label(x+97,93,70,r,blue,paper)
save()
tab('store',[4,99,235],'Speicher|Besonders praktisch|Frühe Prüffrage',['SQLite|Lokale Projektion|Wer schreibt wann?','PostgreSQL|Zentrale Fachdaten|Wie tief sind die Pfade?','Graphdatenbank|Variable Pfade|Wer betreut den Dienst?'])
start('cloud',172)
for x,t in [(0,'Quellen'),(131,'Importeur'),(262,'Projektion')]:label(x,10,106,t,ink,paper)
for x in (108,239):arrow(x,23,x+20,23)
for x,t in [(0,'Agenten'),(131,'Lesedienst')]:label(x,78,106,t,blue,paper)
arrow(108,91,128,91);arrow(239,91,312,39,blue)
label(199,139,166,'Externes Sicherungsziel',red,paper)
line(52,37,52,55,muted);line(52,55,116,55,muted);line(116,55,116,152,muted);arrow(116,152,196,152,muted)
mid(282,119,'Aufbau aus Quellen',9,muted)
save()
start('home',158)
label(0,61,93,'Notebook',ink,paper,32)
arrow(94,77,144,77);mid(119,59,'Zugang',8.4,rust)
box(148,3,220,150,pale)
cap(258,19,'Agentenhost')
for y,t in [(33,'Paseo und OpenCode'),(77,'Lokaler MCP-Prozess'),(121,'Projektdatei und SQLite')]:
 label(164,y,188,t,blue if y==33 else ink if y==121 else red,paper)
 if y<120:arrow(258,y+27,258,y+42)
save()
start('mix',150)
for j,(name,co) in enumerate([('Erster Monat',blue),('Zweiter Monat',red)]):
 dot(103+135*j,12,4,co);txt(112+135*j,12,name,9,ink)
for i,(t,a,b,d,e) in enumerate([('Alle',20,100,12,100),('Schwierig',18,50,8,20),('Einfach',2,50,4,80)]):
 y=44+41*i
 txt(0,y+7,t,10,ink)
 for j,(n,total,co) in enumerate([(a,b,blue),(d,e,red)]):
  w=n/total*465;box(70,y-6+15*j,w,11,co,1)
  txt(76+w,y+15*j,f'{n}/{total}  ·  {n/total:.0%}',9,ink)
save()
start('cost',119)
for j,(t,vals) in enumerate([('Bisher',[36,12,0]),('Mit Abruf',[20.4,12,2.6])]):
 y=18+j*39;txt(0,y,t,10,ink);x=70
 for a,co in zip(vals,[blue,ink,red]):
  if a:box(x,y-11,a*5,22,co,0)
  x+=a*5
 txt(x+6,y,str(round(sum(vals)))+' ct',10,ink)
for i,(x,t,co) in enumerate([(5,'Eingabe',blue),(116,'Ausgabe',ink),(225,'Abruf und Aufbereitung',red)]):
 dot(x,99,4,co);txt(x+9,99,t,9.6,ink)
save()
flow('final',[['Nord','Altes Gerät','Vier Zeichen'],['Park','Alte Nachricht','Welche Uhr?']],['Projekt','R7 führt zu …','Lokale Frage'])
