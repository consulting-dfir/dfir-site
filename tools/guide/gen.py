import json, sys, html
F = "/tmp/fonts"
def ff(fam, pkg, w): return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('file://{F}/{pkg}/package/files/{pkg.split('fontsource-')[1].rsplit('-',1)[0]}-latin-{w}-normal.woff2') format('woff2')}}"
import glob, os
def face(fam, slug, w):
    path = glob.glob(f"{F}/*/package/files/{slug}-latin-{w}-normal.woff2")[0]
    return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('file://{path}') format('woff2')}}"
FONTS = "".join(face("Plex", "ibm-plex-sans", w) for w in (400,500,600,700)) + "".join(face("PlexMono", "ibm-plex-mono", w) for w in (400,500,600))
LOGO = '<svg viewBox="-10 -10 240 290" class="lg"><path d="M110 0 L220 40 L220 130 C220 200 170 245 110 270 C50 245 0 200 0 130 L0 40 Z" fill="none" stroke="#E6EAF0" stroke-width="18" stroke-linejoin="round"/><circle cx="100" cy="120" r="42" fill="none" stroke="#3FB8AF" stroke-width="18"/><line x1="130" y1="150" x2="165" y2="185" stroke="#3FB8AF" stroke-width="20" stroke-linecap="round"/></svg>'
CSS = FONTS + """
@page{size:Letter;margin:0.75in 0.7in 0.8in}
@page :first{margin:0}
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font:10.5pt/1.55 Plex,sans-serif;color:#1B232D}
.mono{font-family:PlexMono,monospace}
.cover{height:11in;width:8.5in;background:#0B0F14;color:#E6EAF0;padding:.85in .8in .7in;display:flex;flex-direction:column;position:relative;overflow:hidden;page-break-after:always}
.cover::before{content:"";position:absolute;right:-1.6in;top:2.2in;width:6in;height:6in;border-radius:50%;border:1px solid #1F2933;box-shadow:0 0 0 .5in rgba(63,184,175,.03),0 0 0 1in rgba(63,184,175,.02)}
.cover::after{content:"";position:absolute;inset:0;background:radial-gradient(#1F2933 1px,transparent 1.4px) 0 0/14px 14px;opacity:.45;-webkit-mask:linear-gradient(200deg,#000,transparent 60%)}
.cover>*{position:relative;z-index:1}
.brand{display:flex;align-items:center;gap:12px}.lg{width:34px;height:41px}
.brand b{display:block;font-size:17pt;letter-spacing:.08em;line-height:1}.brand span{font:9pt PlexMono,monospace;letter-spacing:.32em;color:#6B7684}
.eb{font:600 9pt PlexMono,monospace;letter-spacing:.16em;text-transform:uppercase;color:#3FB8AF;margin:1.6in 0 14px}
.cover h1{font-size:38pt;line-height:1.04;letter-spacing:-.02em;margin:0 0 18px;max-width:6.2in}
.cover .sub{font-size:13pt;color:#9AA4B2;max-width:5.6in;margin:0}
.cover .for{margin-top:22px;font:9pt PlexMono,monospace;color:#6B7684}
.toc{margin-top:auto;border-top:1px solid #1F2933;padding-top:18px;display:grid;grid-template-columns:repeat(2,1fr);gap:6px 30px;font-size:10pt;color:#9AA4B2}
.toc span b{color:#3FB8AF;font-family:PlexMono,monospace;font-weight:500;margin-right:10px}
.print{margin-top:18px;background:rgba(240,84,76,.1);border:1px solid rgba(240,84,76,.45);border-radius:8px;padding:10px 14px;font-size:10pt;color:#F3D2D0}
.cfoot{margin-top:16px;display:flex;justify-content:space-between;font:8.5pt PlexMono,monospace;color:#6B7684}
h2{font-size:17pt;letter-spacing:-.01em;margin:26px 0 12px;display:flex;align-items:baseline;gap:12px;break-after:avoid;color:#0B0F14}
h2 i{font:600 11pt PlexMono,monospace;font-style:normal;color:#fff;background:#0B0F14;border-radius:5px;padding:3px 8px;position:relative;top:-2px}
h2.first{margin-top:0}
h3{font-size:12pt;margin:16px 0 6px;color:#0B0F14;display:flex;align-items:center;gap:8px;break-after:avoid}
h3::before{content:"";width:10px;height:10px;border-radius:50%;background:#3FB8AF}
h3.red::before{background:#F0544C}
ul{margin:0;padding-left:0;list-style:none}
ul li{position:relative;padding-left:18px;margin:4px 0}
ul li::before{content:"";position:absolute;left:0;top:.68em;width:9px;height:2px;background:#3FB8AF}
.chk li{padding-left:26px;margin:7px 0}
.chk li::before{width:13px;height:13px;top:.22em;background:none;border:1.5px solid #3FB8AF;border-radius:3px}
table{width:100%;border-collapse:collapse;font-size:9.8pt;margin:6px 0 4px}
th{background:#0B0F14;color:#E6EAF0;text-align:left;font:600 8.5pt PlexMono,monospace;letter-spacing:.08em;text-transform:uppercase;padding:8px 10px}
td{border-bottom:1px solid #DCE1E7;padding:8px 10px;vertical-align:top}
tr{break-inside:avoid}
td:first-child{font-weight:600;color:#0B0F14}
.rule{background:#0B0F14;color:#fff;border-left:4px solid #F0544C;border-radius:6px;padding:12px 16px;font-weight:600;margin:10px 0 6px;break-inside:avoid}
.step{border:1px solid #DCE1E7;border-radius:8px;padding:8px 14px 6px;margin:8px 0;break-inside:avoid;display:grid;grid-template-columns:1.25in 1fr;gap:12px}
.step .t{font:600 9pt PlexMono,monospace;color:#3FB8AF;text-transform:uppercase;letter-spacing:.06em}
.step .t b{display:block;font:700 11.5pt Plex,sans-serif;color:#0B0F14;text-transform:none;letter-spacing:0;margin-top:2px}
.types{display:grid;grid-template-columns:1fr 1fr;gap:10px;break-inside:auto}
.types>div{border:1px solid #DCE1E7;border-radius:8px;padding:2px 14px 10px;break-inside:avoid}
.law{border-left:3px solid #3FB8AF;padding:2px 0 2px 14px;margin:10px 0;break-inside:avoid}
.law b{color:#0B0F14}
.note{background:#F1F4F7;border-radius:6px;padding:10px 14px;font-size:9.5pt;color:#4A5563;margin-top:8px}
.sheet td{height:.42in}
.sheet td:first-child{width:2.1in}
.cta{margin-top:22px;background:#0B0F14;color:#E6EAF0;border-radius:10px;padding:18px 22px;display:flex;justify-content:space-between;align-items:center;gap:20px;break-inside:avoid}
.cta b{font-size:13pt;display:block}.cta span{color:#9AA4B2;font-size:10pt}
.cta .m{font:600 11pt PlexMono,monospace;color:#3FB8AF;white-space:nowrap}
.pb{break-before:page}
.log td{height:.3in}.log td:first-child{width:1in}.log td:nth-child(2){width:2.4in}
"""
def ul(items, cls=""): return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def build(C):
    o = [f'<!DOCTYPE html><html lang="{C["lang"]}"><head><meta charset="utf-8"><title>{C["title"]}</title><style>{CSS}</style></head><body>']
    o.append(f'''<section class="cover"><div class="brand">{LOGO}<div><b>DFIR</b><span>CONSULTING</span></div></div>
<p class="eb">{C["eb"]}</p><h1>{C["title"]}</h1><p class="sub">{C["sub"]}</p><p class="for">{C["for"]}</p>
<div class="toc">{"".join(f'<span><b>0{i+1}</b>{t}</span>' for i,t in enumerate(C["toc"]))}</div>
<div class="print">{C["print"]}</div></section>''')
    o.append(f'<h2 class="first"><i>01</i>{C["s1"]}</h2>' + ul(C["prep"], "chk"))
    o.append(f'<h2><i>02</i>{C["s2"]}</h2><table><tr>{"".join(f"<th>{x}</th>" for x in C["roleh"])}</tr>' + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in C["roles"]) + "</table>")
    o.append(f'<h2 class="pb"><i>03</i>{C["s3"]}</h2><div class="rule">{C["rule"]}</div>')
    for t, h, items in C["steps"]:
        o.append(f'<div class="step"><div class="t">{t}<b>{h}</b></div>{ul(items)}</div>')
    o.append(f'<div style="break-inside:avoid"><h3>{C["logt"]}</h3><p style="margin:0 0 4px;color:#4A5563;font-size:9.5pt">{C["logp"]}</p><table class="sheet log"><tr>{"".join(f"<th>{x}</th>" for x in C["logh"])}</tr>' + "<tr><td></td><td></td><td></td><td></td></tr>"*3 + "</table></div>")
    o.append(f'<h2 class="pb"><i>04</i>{C["s4"]}</h2><div class="types">' + "".join(f'<div><h3 class="{"red" if i==0 else ""}">{h}</h3>{ul(it)}</div>' for i,(h,it) in enumerate(C["types"])) + "</div>")
    o.append(f'<h2><i>05</i>{C["s5"]}</h2>' + "".join(f'<div class="law">{x}</div>' for x in C["laws"]) + f'<div class="note">{C["legal"]}</div>')
    o.append(f'<h2><i>06</i>{C["s6"]}</h2>' + ul(C["after"]))
    o.append(f'<h2><i>07</i>{C["s7"]}</h2><table class="sheet"><tr>{"".join(f"<th>{x}</th>" for x in C["sheeth"])}</tr>' + "".join(f'<tr><td>{r}</td><td>{"DFIR Consulting" if i==3 else ""}</td><td></td><td>{"urgence@consulting-dfir.com" if i==3 else ""}</td></tr>' for i,r in enumerate(C["sheet"])) + "</table>")
    o.append(f'<div class="cta"><div><b>{C["cta1"]}</b><span>{C["cta2"]}</span></div><div class="m">urgence@consulting-dfir.com</div></div>')
    o.append("</body></html>")
    return "".join(o)
C = json.load(open(sys.argv[1], encoding="utf8"))
open(sys.argv[2], "w", encoding="utf8").write(build(C))
