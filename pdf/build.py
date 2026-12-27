"""Build a self-contained experimental PDF. Sound actions require a supporting reader."""
import wave, numpy as np
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
import pikepdf as p
from pikepdf import Name, Dictionary, Array, String
from pathlib import Path

with wave.open("ALVIN_loop.wav","rb") as w:
    assert w.getsampwidth()==2
    rate=w.getframerate()
    x=np.frombuffer(w.readframes(w.getnframes()),dtype="<i2").reshape(-1,w.getnchannels()).mean(axis=1)/32768
x=x*.55
def speed(v):
    return np.interp(np.arange(0,len(x)-1,v),np.arange(len(x)),x)
variants={"PLAY":x,"STUTTER":np.tile(x[:rate//12],18),"FREEZE":np.tile(x[rate//3:rate//3+rate//20]*np.hanning(rate//20),32),"BOUNCE":np.concatenate([x,x[::-1]]),"WOBBLE":np.interp(np.clip(np.arange(len(x))+rate*.008*np.sin(np.arange(len(x))*2*np.pi*6/rate),0,len(x)-1),np.arange(len(x)),x),"GLITCH":np.repeat(np.round(x[::24]*16)/16,24),"SPIN":speed(1.65),"REVERSE":x[::-1]}
out=Path("dist");out.mkdir(exist_ok=True)
c=canvas.Canvas(str(out/"base.pdf"),pagesize=(600,480))
def rect(x,y,w,h,color):
    c.setFillColor(HexColor(color));c.roundRect(x,y,w,h,8,fill=1,stroke=0)
def label(x,y,t,size=12):
    c.setFillColor(HexColor("#ead8ff"));c.setFont("Helvetica-Bold",size);c.drawString(x,y,t)
rect(0,0,600,480,"#191720");rect(18,416,564,46,"#302638")
label(32,434,"ALVIN.EXE.pdf",23);label(390,437,"PAPERWORK EDITION",10)
rect(18,308,564,92,"#100e16")
c.setStrokeColor(HexColor("#b38aee"))
for i,chunk in enumerate(np.array_split(x,260)):
    c.line(26+i*2.1,354+min(chunk)*72,26+i*2.1,354+max(chunk)*72)
buttons=[]
for i,k in enumerate(variants):
    bx=18+(i%4)*143;by=245-(i//4)*60
    rect(bx,by,135,48,"#49335e");label(bx+12,by+18,k);buttons.append((k,bx,by,135,48))
rect(18,103,564,55,"#b52d45");label(155,124,"ALVIIIIIIIIIN!!!",23)
buttons.append(("STOP",18,103,564,55))
label(20,79,"SIMON.DLL is investigating the PDF specification.",11)
label(20,58,"Click a pad to audition a fixed audio variant. No live DSP.",10)
label(20,40,"Requires a PDF reader supporting Sound actions. Browser support varies.",10)
label(20,22,"Frenetic Research | For optimal performance, do not print.",10)
c.save()
with p.open(out/"base.pdf") as pdf:
    ann=Array()
    for k,bx,by,bw,bh in buttons:
        v=variants.get(k,np.zeros(1))
        raw=(np.clip(v,-.65,.65)*32767).astype(">i2").tobytes()
        sound=pdf.make_stream(raw)
        sound["/Type"]=Name.Sound;sound["/R"]=rate;sound["/C"]=1;sound["/B"]=16;sound["/E"]=Name.Signed
        action=Dictionary(S=Name.Sound,Sound=sound,Volume=1,Synchronous=False,Repeat=False,Mix=False)
        ann.append(pdf.make_indirect(Dictionary(Type=Name.Annot,Subtype=Name.Link,Rect=Array([bx,by,bx+bw,by+bh]),Border=Array([0,0,0]),A=action,Contents=String(k))))
    pdf.pages[0].obj["/Annots"]=ann
    pdf.attachments["THEODORE.wav"]=Path("ALVIN_loop.wav").read_bytes()
    pdf.save(out/"ALVIN.EXE.pdf",min_version="1.7")
(out/"base.pdf").unlink()
with p.open(out/"ALVIN.EXE.pdf") as pdf:
    assert len(pdf.pages)==1 and len(pdf.pages[0].Annots)==9
    assert "THEODORE.wav" in pdf.attachments
    for a in pdf.pages[0].Annots:
        assert a.A.S==Name.Sound and len(a.A.Sound.read_bytes())>0
print("PDF structure verified; reader audio playback requires manual testing.")
