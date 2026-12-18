"""Assemble le rendu PDF : synthèse, rapport technique, puis annexes.

Usage (depuis la racine du dépôt) : python3 scripts/pdf.py
Il faut pandoc, Google Chrome (ou Chromium), pypdf et reportlab.
"""
import io
import re
import shutil
import subprocess
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas

R = Path(__file__).resolve().parent.parent
OUT = R / "rendu"
OUT.mkdir(exist_ok=True)

ANNEXES = ["gestion-de-projet", "installation-proxmox", "reseau-labo-dhcp", "cluster", "ceph",
           "migration-a-chaud", "haute-disponibilite", "ntp", "sauvegarde", "supervision",
           "kvm-seul", "performances-fio", "modeles-cloud-init-packer", "sdn-vxlan", "pve-n4",
           "serveur-mail-pki", "isomesh", "librenms", "ansible", "esxi-vcenter", "glpi-nfs",
           "veeam", "migrations-esxi-proxmox", "essais-xcpng-incus-pve7", "hyper-v",
           "domaine-ad-dhcp-gpo", "pare-feu-opnsense", "journal"]

SAUT = '\n\n```{=html}\n<div class="saut"></div>\n```\n\n'


def lire(p, prefixe_img):
    t = p.read_text(encoding="utf-8")
    # Les annexes descendent d'un niveau : leur titre apparaît dans le sommaire, pas leurs sections.
    t = re.sub(r"^(#+) ", lambda m: "#" + m.group(1) + " ", t, flags=re.M)
    return re.sub(r"\]\((img/)", "](" + prefixe_img + "img/", t)


synthese = (R / "README.md").read_text(encoding="utf-8").split("\n---\n")[0]
synthese = '<div class="synthese">\n\n' + synthese + '\n\n</div>'
rapport = (R / "RAPPORT.md").read_text(encoding="utf-8")
rapport = re.sub(r"## Sommaire\n.*?\n## 1\.", "## 1.", rapport, flags=re.S)
parties = [synthese, rapport, "# Annexes techniques\n\nUne page par sujet, avec les captures et les preuves."]
for a in ANNEXES:
    parties.append(lire(R / "docs" / f"{a}.md", "docs/"))
md = SAUT.join(parties)
(OUT / "rendu.md").write_text(md, encoding="utf-8")

css = OUT / "style.css"
css.write_text("""
@page { size: A4; margin: 18mm 16mm 20mm 16mm; }
body { font-family: Inter, 'DejaVu Sans', sans-serif; font-size: 10pt; line-height: 1.45; color: #1f2328; }
h1 { font-size: 18pt; border-bottom: 2px solid #1f6feb; padding-bottom: 4px; margin-top: 0; }
h2 { font-size: 13pt; margin-top: 18px; break-after: avoid; }
h3 { font-size: 11pt; break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 8.8pt; break-inside: avoid; }
th, td { border: 1px solid #d0d7de; padding: 3px 6px; vertical-align: top; }
th { background: #f3f5f7; }
img { max-width: 100%; max-height: 120mm; display: block; margin: 6px auto; break-inside: avoid; }
p:has(> img) { break-inside: avoid; }
code { font-size: 8.5pt; background: #f3f5f7; padding: 0 2px; }
pre { font-size: 8pt; background: #f3f5f7; padding: 6px; white-space: pre-wrap; }
.saut { break-after: page; }
.synthese { font-size: 9.2pt; line-height: 1.35; }
.synthese h1 { font-size: 16pt; }
.synthese p { margin: 5px 0; }
.synthese ul { margin: 3px 0; }
.synthese img { max-height: 62mm; }
.synthese table { font-size: 8.5pt; }
nav#TOC { break-after: page; }
nav#TOC ul { list-style: none; padding-left: 14px; }
nav#TOC > ul { padding-left: 0; }
nav#TOC a { color: #1f2328; text-decoration: none; }
.titre-toc { font-size: 18pt; font-weight: bold; margin-bottom: 10px; }
a { color: #1f6feb; }
""", encoding="utf-8")

html = OUT / "rendu.html"
subprocess.run(["pandoc", str(OUT / "rendu.md"), "-f", "markdown+pipe_tables-implicit_figures",
                "-t", "html5", "-s", "--toc", "--toc-depth=2", "--metadata", "title=Rendu SAÉ D04",
                "--metadata", "toc-title=Sommaire", "--lua-filter", str(R / "scripts/pdf-filtre.lua"),
                "--css", "style.css", "--resource-path", str(R), "-o", str(html)], check=True, cwd=R)
# Le sommaire vient après la synthèse (page 1) : on le déplace.
h = html.read_text(encoding="utf-8")
h = re.sub(r'<header id="title-block-header">.*?</header>', "", h, flags=re.S)
toc = re.search(r'<nav id="TOC".*?</nav>', h, flags=re.S).group(0)
h = h.replace(toc, "", 1)
premier_saut = h.index('<div class="saut"></div>')
h = h[:premier_saut] + '<div class="saut"></div>' + toc + h[premier_saut + len('<div class="saut"></div>'):]
h = h.replace('href="style.css"', f'href="{css.as_uri()}"')
h = re.sub(r'src="(docs/[^"]+)"', lambda m: f'src="{(R / m.group(1)).as_uri()}"', h)
html.write_text(h, encoding="utf-8")

brut = OUT / "brut.pdf"
chrome = shutil.which("google-chrome") or shutil.which("chromium")
subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={brut}", html.as_uri()], check=True, capture_output=True)

# Numéros de page
lecteur = PdfReader(str(brut))
ecrivain = PdfWriter()
n = len(lecteur.pages)
for i, page in enumerate(lecteur.pages):
    w, hgt = float(page.mediabox.width), float(page.mediabox.height)
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(w, hgt))
    c.setFont("Helvetica", 8)
    c.setFillGray(0.4)
    c.drawCentredString(w / 2, 22, f"{i + 1} / {n}")
    c.drawString(45, 22, "SAÉ 3.DevCloud.04 · Tao Berneron et Alexandre Dimopoulos")
    c.save()
    buf.seek(0)
    page.merge_page(PdfReader(buf).pages[0])
    ecrivain.add_page(page)
# Images allégées : 1600 pixels au plus, JPEG qualité 80
for page in ecrivain.pages:
    for img in page.images:
        im = img.image.convert("RGB")
        im.thumbnail((1600, 1600))
        img.replace(im, quality=80)
ecrivain.compress_identical_objects()
with open(OUT / "rendu-sae-d04.pdf", "wb") as f:
    ecrivain.write(f)
for tmp in [brut, html, css, OUT / "rendu.md"]:
    tmp.unlink()
print("rendu/rendu-sae-d04.pdf :", n, "pages")
