"""Génération des supports PDF téléchargeables."""
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def glossary_pdf(terms):
    out=BytesIO(); c=canvas.Canvas(out,pagesize=A4); width,height=A4; y=height-50
    c.setTitle("Glossaire boursier pédagogique")
    c.setFont("Helvetica-Bold",18); c.drawString(48,y,"Glossaire boursier — aide-mémoire"); y-=32
    c.setFont("Helvetica",10)
    for term,definition in terms:
        if y<70: c.showPage(); y=height-50; c.setFont("Helvetica",10)
        c.setFont("Helvetica-Bold",11); c.drawString(48,y,term[:90]); y-=15
        c.setFont("Helvetica",9)
        for start in range(0,len(definition),105): c.drawString(52,y,definition[start:start+105]); y-=12
        y-=8
    c.save(); out.seek(0); return out.getvalue()

def certificate_pdf(name,score):
    out=BytesIO(); c=canvas.Canvas(out,pagesize=A4); w,h=A4
    c.setStrokeColorRGB(.05,.38,.3); c.setLineWidth(3); c.roundRect(35,35,w-70,h-70,16)
    c.setFont("Helvetica-Bold",24); c.drawCentredString(w/2,h-180,"ATTESTATION DE PARTICIPATION")
    c.setFont("Helvetica",15); c.drawCentredString(w/2,h-250,"Décernée à")
    c.setFont("Helvetica-Bold",22); c.drawCentredString(w/2,h-292,name[:48])
    c.setFont("Helvetica",13); c.drawCentredString(w/2,h-345,"pour avoir suivi le parcours pédagogique")
    c.drawCentredString(w/2,h-368,"Mon professeur de bourse — BRVM")
    c.setFont("Helvetica-Bold",18); c.drawCentredString(w/2,h-430,f"Score obtenu : {score}/100")
    c.setFont("Helvetica-Oblique",10); c.drawCentredString(w/2,90,"Attestation pédagogique non diplômante, délivrée par cette application.")
    c.save(); out.seek(0); return out.getvalue()
