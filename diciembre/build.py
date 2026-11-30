# -*- coding: utf-8 -*-
"""Genera el plan de contenido de diciembre de Recovery en HTML."""
import html, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from datos import VIDEOS, CARRUSELES, EXTRAS, HALLAZGOS, REFS, MUESTRA

E = lambda t: html.escape(str(t))
BR = lambda t: E(t).replace("\n", "<br>")
P = lambda t: "".join(f"<p>{E(x)}</p>" for x in str(t).split("\n") if x.strip())

CAL = [
    ("Mar 1",  "v", "V1 · Lo que la máquina ve · 40 s", True),
    ("Vie 4",  "c", "C1 · Lo que nadie te dice de la incontinencia", True),
    ("Mié 9",  "v", "V2 · El músculo que ningún hombre entrena · 22 s", True),
    ("Sáb 12", "c", "C2 · Cinco pruebas que puedes hacer ahora mismo", False),
    ("Mié 16", "v", "V3 · Diez segundos de cuello · 10 s", False),
    ("Sáb 19", "c", "C3 · Regala movimiento", False),
    ("Jue 24", "x", "Arte · Feliz Navidad", False),
    ("Lun 28", "v", "V4 · Lo que vimos este año · 28 s", False),
    ("Jue 31", "x", "Arte · Feliz Fin de Año", False),
]

M = lambda n: f"{n:,}".replace(",", ".")

def ref_html(k):
    if not k or k not in REFS: return ""
    r = REFS[k]
    g = r["g"] / r["v"] * 100
    c = r["c"] / r["v"] * 100
    km = r["k"] / r["v"] * 1000
    return (f'<div class="refc"><b>La referencia real en que se apoya</b>'
            f'<span class="rt">{E(r["t"])}</span>'
            f'<span class="ra">{E(r["a"])} · {M(r["s"])} seguidores · {r["d"]:.0f} s</span>'
            f'<div class="rm"><span><i>{M(r["v"])}</i>vistas</span>'
            f'<span><i>{M(r["g"])}</i>guardados · {g:.2f} %</span>'
            f'<span><i>{M(r["c"])}</i>compartidos</span>'
            f'<span><i>{km:.2f}</i>comentarios por mil</span></div>'
            f'<a href="{E(r["u"])}" target="_blank" rel="noopener">Ver la pieza ↗</a></div>')


def venta_html(x):
    w = x.get("venta")
    if not w: return ""
    return (f'<div class="vta"><b>Qué le pedimos a quien lo ve</b>'
            f'<span class="vp">{E(w["pide"])}</span>'
            f'<div class="vg"><span><i>Cómo</i>{E(w["como"])}</span>'
            f'<span><i>Por qué así</i>{E(w["por"])}</span></div></div>')


def video_html(v):
    esc = "".join(
        f'<div class="escena"><div class="eh"><span>Escena {i+1}</span>{E(e[0])}</div>'
        f'<dl><dt>Qué se ve</dt><dd>{E(e[1])}</dd>'
        + (f'<dt>Qué se dice</dt><dd class="say">{E(e[2])}</dd>' if e[2] else "")
        + (f'<dt>Texto en pantalla</dt><dd class="ot">{E(e[3])}</dd>' if e[3] else "")
        + "</dl></div>"
        for i, e in enumerate(v["esc"])
    )
    dicho = " ".join(e[2] for e in v["esc"] if e[2])
    g = "".join(
        f'<div class="gk"><b>{E(h[0])}</b><span class="gf">«{E(h[1])}»</span>'
        f'<span class="gp">{E(h[2])}</span><span class="gn">{E(h[3])}</span></div>'
        for h in v["g"]
    )
    f = v["ficha"]
    pri = '<span class="tag pri">Prioridad del mes</span>' if v["pri"] else ""
    return f"""<article class="pieza" id="v{v['n']}">
  <div class="fono">
    <div class="fbg"></div>
    <div class="fid">Video {v['n']}</div>
    <div class="fhook">{E(v['gancho'])}</div>
    <div class="fbar"><i></i></div>
    <div class="fft"><span>0:00 / 0:{v['dur']:02d}</span><img src="assets/recovery-logo.svg" alt=""></div>
  </div>
  <div class="pbody">
    <span class="fechita">{E(v['fecha'])} · {E(v['sem'])}</span>
    <h4>Video {v['n']} · {E(v['t'])}</h4>
    <div class="tags">{pri}<span class="tag">{E(v['fmt'])}</span><span class="tag">{v['dur']} s</span>
      <span class="tag c">{E(v['perfil'])}</span><span class="tag">{E(v['prop'])}</span></div>
    <div class="caja idea"><b>La idea</b>{P(v['idea'])}</div>
    <div class="caja por"><b>Por qué esta pieza y no otra</b>{P(v['por'])}</div>
    {venta_html(v)}
    {ref_html(v.get('ref'))}
    <div class="dos">
      <div class="caja"><b>Quién aparece</b>{P(v['quien'])}</div>
      <div class="caja"><b>Música y sonido</b>{P(v['musica'])}</div>
    </div>
    <div class="subt">Guion completo, escena por escena</div>
    <div class="escenas">{esc}</div>
    <details class="texto"><summary>Texto corrido para leer en cámara</summary><p>{E(dicho)}</p></details>
    <div class="caja post"><b>Texto del post</b>{P(v['post'])}</div>
    <div class="subt">Tres ganchos para probar · patrón viral, híbrido y giro propio</div>
    <div class="ganchos">{g}</div>
    <div class="ficha">
      <span><b>Estructura F100K</b>{E(v['est'])}</span>
      <span><b>Pilar</b>{E(f['pilar'])}</span>
      <span><b>Gatillos</b>{E(' · '.join(f['gat']))}</span>
      <span><b>Llamado a la acción</b>{E(f['cta'])}</span>
      <span><b>A dónde alimenta</b>{E(f['destino'])}</span>
      <span><b>Cómo se mide esta pieza</b>{E(f['kpi'])}</span>
    </div>
    <div class="nota"><b>Nota de producción</b> {E(v['nota'])}</div>
  </div>
</article>"""


def carro_html(c):
    n = len(c["lam"])
    sl = "".join(
        f'<div class="lam l{i%3}"><span class="lk">Lámina {i+1} de {n}</span>'
        f'<div class="lt">{BR(t)}</div>'
        f'<img class="llg" src="assets/recovery-logo.svg" alt=""></div>'
        for i, t in enumerate(c["lam"])
    )
    pri = '<span class="tag pri">Prioridad del mes</span>' if c["pri"] else ""
    return f"""<article class="pieza caro" id="c{c['n']}">
  <div class="pbody full">
    <span class="fechita">{E(c['fecha'])} · {E(c['sem'])}</span>
    <h4>Carrusel {c['n']} · {E(c['t'])}</h4>
    <div class="tags">{pri}<span class="tag">{n} láminas</span><span class="tag">{E(c['fmt'])}</span>
      <span class="tag">Objetivo: {E(c['obj'])}</span><span class="tag c">{E(c['perfil'])}</span></div>
    <div class="caja idea"><b>La idea</b>{P(c['idea'])}</div>
    <div class="caja por"><b>Por qué esta pieza y no otra</b>{P(c['por'])}</div>
    {venta_html(c)}
    {ref_html(c.get('ref'))}
    <div class="subt">Las láminas con su texto final · desliza →</div>
    <div class="tira" tabindex="0">{sl}</div>
    <div class="caja"><b>Soporte visual</b><p>{E(c['soporte'])}</p></div>
    <div class="caja post"><b>Texto del post</b>{P(c['post'])}</div>
    <div class="ficha">
      <span><b>Formato F100K</b>{E(c['fmt'])}</span>
      <span><b>Llamado a la acción</b>{E(c['cta'])}</span>
    </div>
    <div class="nota"><b>Nota de producción</b> {E(c['nota'])}</div>
  </div>
</article>"""


cal = "".join(
    f'<div class="crow {k}{" pri" if p else ""}"><span class="cd">{E(d)}</span>'
    f'<span class="ct">{"Video" if k=="v" else ("Carrusel" if k=="c" else "Extra")}</span>'
    f'<span class="cn">{E(t)}</span></div>'
    for d, k, t, p in CAL
)

hall = "".join(
    f'<div class="hz"><span class="hn">{E(h["n"])}</span><div><h5>{E(h["t"])}</h5>'
    f'<p>{E(h["d"])}</p><p class="cav"><b>Matiz:</b> {E(h["c"])}</p></div></div>'
    for h in HALLAZGOS
)

PIEZAS = [(f"Video {v['n']}", v["t"], v["venta"]["pide"]) for v in VIDEOS] + \
         [(f"Carrusel {c['n']}", c["t"], c["venta"]["pide"]) for c in CARRUSELES]
pedidos = "".join(
    f'<div class="crow" style="grid-template-columns:150px 1fr"><span class="cd">{E(a)}</span>'
    f'<span class="cn"><b style="color:var(--blanco)">{E(c)}</b><br>'
    f'<span style="color:var(--txt3);font-size:13px">{E(b)}</span></span></div>'
    for a, b, c in PIEZAS
)

extras = "".join(
    f'<div class="caja"><span class="fechita">{E(x["fecha"])}</span><h5>{E(x["t"])}</h5>'
    f'<span class="tag">{E(x["tipo"])}</span>{P(x["d"])}<p class="lprop">{E(x["l"])}</p></div>'
    for x in EXTRAS
)

CSS = """
:root{
 --negro:#FBFAF7;--carbon:#FFFFFF;--carbon2:#F1EEE8;--borde:rgba(23,23,26,.14);
 --blanco:#17171A;--txt:#2B2926;--txt2:#5E5A54;--txt3:#8B867E;
 --rojo:#C8102E;--rojo-cl:#C8102E;--ambar:#9A6B00;--naranja:#C25A12;--azul:#1E6BA8;
 --aura1:rgba(228,27,43,.10);--aura2:rgba(244,120,42,.06);
 --sombra:0 1px 2px rgba(23,23,26,.05),0 18px 44px -24px rgba(23,23,26,.4);
 --grad:linear-gradient(90deg,#F4782A 0%,#FFD102 28%,#E41B2B 62%,#8B2828 100%);
 --display:"Archivo","Helvetica Neue",Arial,sans-serif;
 --body:"IBM Plex Sans","Helvetica Neue",Arial,sans-serif;
 --mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;
}
:root[data-theme="dark"]{
 --negro:#0A0A0B;--carbon:#131315;--carbon2:#1B1B1E;--borde:rgba(255,255,255,.12);
 --blanco:#FFFFFF;--txt:#EFECE6;--txt2:#A29E97;--txt3:#6E6A64;
 --rojo:#E41B2B;--rojo-cl:#F2555F;--ambar:#FFD102;--naranja:#F4782A;--azul:#8FC0E4;
 --aura1:rgba(228,27,43,.26);--aura2:rgba(244,120,42,.11);
 --sombra:0 26px 60px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.09);
}
.tema{position:fixed;top:14px;right:14px;z-index:60;display:flex;gap:2px;padding:3px;border-radius:99px;
 background:var(--carbon);border:1px solid var(--borde);box-shadow:var(--sombra)}
.tema button{width:34px;height:30px;border:0;border-radius:99px;background:none;color:var(--txt3);
 cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0}
.tema button svg{width:16px;height:16px}
.tema button[aria-pressed="true"]{background:var(--grad);color:#17171A}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--negro);color:var(--txt);font-family:var(--body);font-size:16px;line-height:1.62;-webkit-font-smoothing:antialiased}
img{max-width:100%}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
.mono{font-family:var(--mono);font-size:10px;font-weight:600;letter-spacing:.19em;text-transform:uppercase;color:var(--txt3)}
.gr{height:3px;width:44px;border:0;border-radius:99px;background:var(--grad);margin:0 0 22px}

/* portada */
.hero{position:relative;overflow:hidden;background:var(--negro);padding:40px 0 0;color-scheme:light}
.hero .aura{position:absolute;right:-8%;top:-10%;width:min(70%,760px);aspect-ratio:1;pointer-events:none;
 background:radial-gradient(closest-side,var(--aura1),var(--aura2) 48%,transparent 72%)}
.top{display:flex;align-items:center;gap:12px;flex-wrap:wrap;position:relative}
.top img{width:62px}
.top .marca{font-family:var(--display);font-stretch:80%;font-weight:800;font-size:21px;letter-spacing:.05em;text-transform:uppercase;color:var(--blanco);line-height:1}
.top .et{font-family:var(--mono);font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:var(--txt3);padding-left:14px;border-left:1px solid var(--borde)}
.hgrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(280px,.6fr);gap:48px;align-items:center;padding:52px 0 56px;position:relative}
h1{font-family:var(--display);font-stretch:76%;font-weight:860;font-size:clamp(34px,5vw,58px);line-height:1.02;
 margin:0 0 18px;text-transform:uppercase;color:var(--blanco);letter-spacing:-.012em}
.hsub{font-size:clamp(17px,2vw,21px);line-height:1.42;color:var(--txt);margin:0 0 24px;max-width:34ch}
.hsub b{color:var(--blanco);font-weight:600}
.hnota{font-size:13.8px;color:var(--txt3);line-height:1.6;padding-top:18px;border-top:1px solid var(--borde);max-width:44ch;margin:0}
.hfoto{margin:0;border-radius:18px;overflow:hidden;aspect-ratio:4/5;box-shadow:var(--sombra)}
.hfoto img{width:100%;height:100%;object-fit:cover;object-position:52% 72%;display:block}

/* tira de cifras */
.tirawrap{background:var(--carbon);border-top:1px solid var(--borde);border-bottom:1px solid var(--borde)}
.tira{max-width:1080px;margin:0 auto;padding:0 20px;display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr))}
.tira>div{padding:20px 22px;border-left:1px solid var(--borde)}
.tira>div:first-child{border-left:0}
.tira .k{font-family:var(--mono);font-size:9px;letter-spacing:.15em;text-transform:uppercase;color:var(--txt3);display:block}
.tira b{font-family:var(--display);font-stretch:74%;font-weight:900;font-size:30px;line-height:1.1;display:block;color:var(--blanco);margin:5px 0 2px}
.tira b.g{background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.tira .nn{font-size:12px;color:var(--txt3);display:block;line-height:1.4}

/* secciones */
section{padding:64px 0 10px}
.sh{margin-bottom:28px}
.sh h2{font-family:var(--display);font-stretch:78%;font-weight:860;text-transform:uppercase;
 font-size:clamp(25px,3.4vw,38px);line-height:1.05;margin:0 0 10px;color:var(--blanco);letter-spacing:-.01em}
.sh p{margin:0;color:var(--txt2);max-width:62ch;font-size:15.5px}

.caja{background:var(--carbon);border:1px solid var(--borde);border-radius:4px;padding:18px 20px}
.caja>b:first-child{font-family:var(--mono);font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;
 color:var(--txt3);display:block;margin-bottom:9px;font-weight:600}
.caja p{margin:0 0 9px;font-size:14.4px;color:var(--txt2);line-height:1.6}
.caja p:last-child{margin:0}
.caja.idea{border-left:3px solid transparent;border-image:var(--grad) 1}
.caja.por{background:var(--carbon2)}
.caja.post p{color:var(--txt);white-space:pre-line}
.caja h5{font-family:var(--display);font-stretch:82%;font-weight:840;text-transform:uppercase;font-size:17px;margin:4px 0 9px;color:var(--blanco)}
.lprop{color:var(--txt)!important;font-style:italic}
.dos{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px;margin-top:14px}
.g2{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:16px}

/* calendario */
.cal{border:1px solid var(--borde);border-radius:4px;overflow:hidden;background:var(--carbon)}
.crow{display:grid;grid-template-columns:86px 92px 1fr;gap:12px;align-items:center;
 padding:13px 16px;border-bottom:1px solid var(--borde);font-size:14.4px}
.crow:last-child{border-bottom:0}
.crow .cd{font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--txt2)}
.crow .ct{font-family:var(--mono);font-size:9px;letter-spacing:.12em;text-transform:uppercase;
 padding:3px 8px;border-radius:99px;text-align:center;border:1px solid var(--borde);color:var(--txt3)}
.crow.v .ct{color:var(--rojo);border-color:color-mix(in srgb,var(--rojo) 45%,transparent);background:color-mix(in srgb,var(--rojo) 11%,transparent);font-weight:700}
.crow.c .ct{color:var(--ambar);border-color:color-mix(in srgb,var(--ambar) 40%,transparent);background:color-mix(in srgb,var(--ambar) 12%,transparent);font-weight:700}
.crow .cn{color:var(--txt)}
.crow.pri{background:color-mix(in srgb,var(--rojo) 6%,transparent)}
.crow.pri .cn::after{content:" · prioridad";color:var(--rojo-cl);font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase}
.crow.x .cn{color:var(--txt3)}

/* piezas */
.pieza{display:grid;grid-template-columns:260px minmax(0,1fr);gap:30px;margin:0 0 54px;align-items:start}
.pieza.caro{grid-template-columns:1fr}
.pbody{min-width:0}
.fechita{font-family:var(--mono);font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--rojo-cl);display:block;margin-bottom:7px}
.pieza h4{font-family:var(--display);font-stretch:78%;font-weight:860;text-transform:uppercase;
 font-size:clamp(21px,2.6vw,28px);line-height:1.08;margin:0 0 13px;color:var(--blanco)}
.tags{display:flex;flex-wrap:wrap;gap:7px;margin-bottom:16px}
.tag{font-family:var(--mono);font-size:9px;letter-spacing:.1em;text-transform:uppercase;
 padding:4px 9px;border:1px solid var(--borde);border-radius:99px;color:var(--txt3)}
.tag.c{border-color:color-mix(in srgb,var(--azul) 45%,transparent);color:var(--azul)}
.tag.pri{border:0;background:var(--grad);color:#17171A;font-weight:700}

/* maqueta de celular */
.fono{position:sticky;top:18px;aspect-ratio:9/16;border-radius:20px;overflow:hidden;
 background:#111;box-shadow:0 20px 50px rgba(0,0,0,.6),0 0 0 1px rgba(255,255,255,.1)}
.fbg{position:absolute;inset:0;background:
  radial-gradient(120% 80% at 70% 15%,rgba(228,27,43,.42),transparent 60%),
  radial-gradient(90% 60% at 10% 90%,rgba(244,120,42,.3),transparent 62%),#141416}
.fid{position:absolute;top:14px;left:14px;font-family:var(--mono);font-size:8.5px;letter-spacing:.16em;
 text-transform:uppercase;color:rgba(255,255,255,.72);background:rgba(0,0,0,.42);padding:4px 8px;border-radius:99px}
.fhook{position:absolute;left:16px;right:16px;top:50%;transform:translateY(-50%);
 font-family:var(--display);font-stretch:72%;font-weight:900;text-transform:uppercase;
 font-size:clamp(17px,2.1vw,21px);line-height:1.04;color:#fff;text-shadow:0 2px 18px rgba(0,0,0,.6)}
.fbar{position:absolute;left:14px;right:14px;bottom:40px;height:2px;background:rgba(255,255,255,.26);border-radius:9px}
.fbar i{display:block;width:22%;height:100%;background:#fff;border-radius:9px}
.fft{position:absolute;left:14px;right:14px;bottom:16px;display:flex;align-items:center;justify-content:space-between}
.fft span{font-family:var(--mono);font-size:9px;color:rgba(255,255,255,.8)}
.fft img{width:26px;opacity:.9}

.subt{font-family:var(--mono);font-size:9.5px;letter-spacing:.15em;text-transform:uppercase;color:var(--txt3);
 margin:22px 0 11px;padding-bottom:8px;border-bottom:1px solid var(--borde)}
.escenas{display:grid;gap:10px}
.escena{background:var(--carbon);border:1px solid var(--borde);border-radius:4px;padding:14px 16px}
.eh{font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--txt3);
 margin-bottom:9px;display:flex;gap:9px;align-items:center}
.eh span{background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent;font-weight:700}
.escena dl{margin:0;display:grid;grid-template-columns:106px minmax(0,1fr);gap:5px 12px}
.escena dt{font-family:var(--mono);font-size:9px;letter-spacing:.07em;text-transform:uppercase;color:var(--txt3);padding-top:3px}
.escena dd{margin:0;font-size:14.2px;color:var(--txt2);line-height:1.55}
.escena dd.say{color:var(--txt);font-style:italic}
.escena dd.ot{font-family:var(--display);font-stretch:76%;font-weight:800;text-transform:uppercase;
 color:var(--blanco);letter-spacing:.02em;font-size:14px}
.texto{margin-top:12px;background:var(--carbon2);border:1px solid var(--borde);border-radius:4px;padding:12px 16px}
.texto summary{cursor:pointer;font-family:var(--mono);font-size:9.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--txt2)}
.texto p{margin:11px 0 0;font-size:14.4px;color:var(--txt);line-height:1.7}
.caja.post{margin-top:16px}

.ganchos{display:grid;grid-template-columns:repeat(auto-fit,minmax(248px,1fr));gap:13px}
.gk{background:var(--carbon);border:1px solid var(--borde);border-top:3px solid transparent;border-image:var(--grad) 1;
 border-image-slice:1;padding:15px 17px}
.gk b{display:block;font-family:var(--mono);font-size:9px;letter-spacing:.13em;text-transform:uppercase;color:var(--rojo-cl);margin-bottom:9px}
.gk .gf{display:block;font-size:15px;font-weight:600;color:var(--blanco);line-height:1.35;margin-bottom:8px}
.gk .gp{display:block;font-size:13.2px;color:var(--txt2);line-height:1.5;margin-bottom:7px}
.gk .gn{display:block;font-size:12.2px;color:var(--txt3);line-height:1.45}

.ficha{display:grid;grid-template-columns:repeat(auto-fit,minmax(215px,1fr));gap:1px;background:var(--borde);
 border:1px solid var(--borde);border-radius:4px;overflow:hidden;margin-top:18px}
.ficha span{background:var(--negro);padding:12px 15px;font-size:13.4px;color:var(--txt2);line-height:1.5}
.ficha span.ancho{grid-column:1/-1}
.ficha b{display:block;font-family:var(--mono);font-size:8.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--txt3);margin-bottom:4px;font-weight:600}
.nota{margin-top:14px;font-size:13.4px;color:var(--txt3);line-height:1.55;padding-left:13px;border-left:2px solid color-mix(in srgb,var(--ambar) 45%,transparent)}
.nota b{font-family:var(--mono);font-size:9px;letter-spacing:.12em;text-transform:uppercase;color:var(--ambar);margin-right:6px}

/* laminas de carrusel */
.tira{display:flex;gap:13px;overflow-x:auto;padding:3px 3px 16px;scroll-snap-type:x mandatory}
.tira::-webkit-scrollbar{height:7px}
.tira::-webkit-scrollbar-thumb{background:color-mix(in srgb,var(--blanco) 25%,transparent);border-radius:9px}
.lam{flex:0 0 232px;aspect-ratio:4/5;border-radius:9px;padding:19px 17px;position:relative;scroll-snap-align:start;
 display:flex;flex-direction:column;justify-content:center;border:1px solid var(--borde)}
.lam.l0{background:linear-gradient(160deg,#1a1012,#0d0d0e)}
.lam.l1{background:#141416}
.lam.l2{background:linear-gradient(160deg,#16120a,#0d0d0e)}
.lam:first-child{background:linear-gradient(155deg,#E41B2B 0%,#8B2828 58%,#2a0e10 100%)}
.lam:last-child{background:linear-gradient(155deg,#F4782A 0%,#E41B2B 70%,#2a0e10 100%)}
.lk{position:absolute;top:11px;left:15px;font-family:var(--mono);font-size:8px;letter-spacing:.13em;
 text-transform:uppercase;color:rgba(255,255,255,.5)}
.lt{font-family:var(--display);font-stretch:84%;font-weight:600;font-size:13.2px;line-height:1.38;color:#fff;white-space:normal}
.llg{position:absolute;bottom:12px;right:14px;width:24px;opacity:.65}

/* pedido comercial */
.vta{margin-top:14px;background:color-mix(in srgb,var(--rojo) 7%,var(--carbon));
 border:1px solid color-mix(in srgb,var(--rojo) 28%,transparent);
 border-left:3px solid var(--rojo);border-radius:4px;padding:15px 17px}
.vta>b{font-family:var(--mono);font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--rojo);
 display:block;margin-bottom:8px;font-weight:600}
.vta .vp{display:block;font-family:var(--display);font-stretch:84%;font-weight:840;font-size:19px;
 line-height:1.2;color:var(--blanco);margin-bottom:12px}
.vg{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:13px}
.vg span{font-size:13.6px;color:var(--txt2);line-height:1.55}
.vg i{display:block;font-family:var(--mono);font-size:8.5px;letter-spacing:.13em;text-transform:uppercase;
 color:var(--txt3);font-style:normal;margin-bottom:3px}

/* referencia real */
.refc{margin-top:14px;background:var(--carbon2);border:1px solid var(--borde);border-left:3px solid var(--azul);
 border-radius:4px;padding:15px 17px}
.refc>b{font-family:var(--mono);font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--azul);
 display:block;margin-bottom:9px;font-weight:600}
.refc .rt{display:block;font-size:14.6px;color:var(--blanco);font-weight:600;line-height:1.35}
.refc .ra{display:block;font-family:var(--mono);font-size:11.5px;color:var(--txt3);margin:4px 0 11px}
.rm{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:1px;background:var(--borde);
 border:1px solid var(--borde);border-radius:3px;overflow:hidden}
.rm span{background:var(--negro);padding:9px 11px;font-family:var(--mono);font-size:10px;letter-spacing:.07em;
 text-transform:uppercase;color:var(--txt3);line-height:1.3}
.rm i{display:block;font-family:var(--display);font-stretch:76%;font-weight:860;font-style:normal;
 font-size:19px;color:var(--blanco);letter-spacing:-.01em;margin-bottom:2px}
.refc a{display:inline-block;margin-top:10px;font-family:var(--mono);font-size:10px;letter-spacing:.12em;
 text-transform:uppercase;color:var(--azul);text-decoration:none;border-bottom:1px solid color-mix(in srgb,var(--azul) 40%,transparent)}

/* hallazgos */
.hz{display:grid;grid-template-columns:52px minmax(0,1fr);gap:18px;padding:22px 0;border-bottom:1px solid var(--borde)}
.hz:last-child{border-bottom:0}
.hn{font-family:var(--display);font-stretch:74%;font-weight:900;font-size:34px;line-height:1;
 background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.hz h5{font-family:var(--display);font-stretch:82%;font-weight:840;font-size:19px;line-height:1.2;
 margin:0 0 9px;color:var(--blanco);text-transform:none}
.hz p{margin:0 0 9px;font-size:14.6px;color:var(--txt2);line-height:1.62}
.hz p.cav{font-size:13.4px;color:var(--txt3);padding-left:13px;border-left:2px solid var(--borde);margin:0}
.hz p.cav b{color:var(--txt2)}

/* cierre */
.pasos{counter-reset:pp;list-style:none;padding:0;margin:0}
.pasos li{counter-increment:pp;position:relative;padding:0 0 0 40px;margin:15px 0;font-size:14.8px;color:var(--txt2);line-height:1.6}
.pasos li::before{content:counter(pp);position:absolute;left:0;top:0;width:26px;height:26px;border-radius:50%;
 background:var(--grad);color:#111;font-family:var(--mono);font-size:11px;font-weight:700;
 display:flex;align-items:center;justify-content:center}
.pasos li b{color:var(--blanco)}
footer{border-top:1px solid var(--borde);margin-top:70px;padding:28px 0 60px;color:var(--txt3);font-size:13px}

@media(max-width:860px){
 .hz{grid-template-columns:1fr;gap:6px;padding:18px 0}
 .hn{font-size:26px}
 .hgrid{grid-template-columns:1fr;gap:28px;padding:30px 0 34px}
 .hfoto{max-width:320px;margin:0 auto}
 .pieza{grid-template-columns:1fr;gap:20px}
 .fono{position:relative;top:0;max-width:260px;margin:0 auto}
 .escena dl{grid-template-columns:1fr;gap:2px 0}
 .escena dt{padding-top:7px}
 .crow{grid-template-columns:70px 80px;row-gap:6px}
 .crow .cn{grid-column:1/-1}
}
"""

HTML = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Recovery · Plan de contenido de diciembre 2026</title>
<meta name="description" content="Las 7 piezas de diciembre de Recovery, con guion escena por escena, láminas y ganchos. Metodología FÓRMULA 100K.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..900&subset=latin,latin-ext&family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@300;400;500;600;700&display=swap">
<style>{CSS}</style>
</head>
<body>

<div class="tema" role="group" aria-label="Tema del documento">
  <button type="button" id="t-cla" aria-pressed="true" title="Fondo claro" aria-label="Fondo claro">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2v2.4M12 19.6V22M2 12h2.4M19.6 12H22M4.9 4.9l1.7 1.7M17.4 17.4l1.7 1.7M19.1 4.9l-1.7 1.7M6.6 17.4l-1.7 1.7"/></svg></button>
  <button type="button" id="t-osc" aria-pressed="false" title="Fondo oscuro" aria-label="Fondo oscuro">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.5 14.5A8.6 8.6 0 0 1 9.5 3.5a8.6 8.6 0 1 0 11 11Z"/></svg></button>
</div>

<div class="hero">
  <div class="aura"></div>
  <div class="wrap">
    <div class="top"><img src="assets/recovery-logo.svg" alt=""><span class="marca">Recovery</span>
      <span class="et">Plan de contenido · Diciembre 2026</span></div>
    <div class="hgrid">
      <div>
        <hr class="gr">
        <h1>Siete piezas<br>y un cambio de formato</h1>
        <p class="hsub">Llega la <b>máquina de suelo pélvico</b>, arranca la pauta y cambia la forma de los videos: <b>la mitad de largos</b>.</p>
        <p class="hnota">Las siete piezas piden algo concreto: cinco piden agendar una valoración, una pide comprar el bono. Construido sobre 105 piezas reales del nicho, con guion escena por escena y la referencia de cada idea.</p>
      </div>
      <figure class="hfoto"><img src="assets/equipo-portada-45.webp" alt="Equipo de fisioterapeutas de Recovery"></figure>
    </div>
  </div>
</div>

<div class="tirawrap"><div class="tira">
  <div><span class="k">Piezas del plan</span><b>7</b><span class="nn">4 videos · 3 carruseles · más 2 artes</span></div>
  <div><span class="k">Referencias analizadas</span><b class="g">105</b><span class="nn">TikTok · 7 búsquedas · 6 meses</span></div>
  <div><span class="k">Duración media nueva</span><b>25 s</b><span class="nn">Hoy el promedio de Recovery es 44</span></div>
  <div><span class="k">Piezas que piden cita</span><b class="g">5 de 7</b><span class="nn">Más el bono y la guía, que también pide cita</span></div>
</div></div>

<div class="wrap">

<section>
  <div class="sh"><hr class="gr"><h2>Lo que dicen {MUESTRA["piezas"]} piezas del nicho</h2>
  <p>Antes de escribir una sola idea se revisaron {MUESTRA["piezas"]} publicaciones reales de fisioterapia y suelo pélvico en TikTok —{MUESTRA["busquedas"]} búsquedas, {MUESTRA["ventana"]}, ordenadas por rendimiento— para no proponer desde la intuición. Seis cosas cambiaron el plan.</p></div>
  <div class="hallazgos">{hall}</div>
  <div class="nota" style="margin-top:20px"><b>Cómo leer esto</b> Las cifras son de la muestra tomada el {MUESTRA["fecha"]} y cada pieza del plan enlaza la referencia concreta en la que se apoya, con sus números. Ninguna idea de este documento sale de una corazonada.</div>
</section>

<section>
  <div class="sh"><hr class="gr"><h2>La decisión de fondo</h2>
  <p>Antes del calendario hay una decisión que cambia cómo se escriben tres de las siete piezas. Conviene explicarla, porque no es obvia.</p></div>
  <div class="caja idea" style="margin-bottom:16px">
    <b>Suelo pélvico no puede pedir comentarios</b>
    <p>Las dos publicaciones de suelo pélvico que Recovery hizo en 2026 obtuvieron <b>0 y 1 comentario</b>. Es el peor resultado del año, y es fácil leerlo mal: parece que el tema no interesa.</p>
    <p>No es eso. El perfil de clienta que Recovery tiene definido —el del ejercicio de design thinking— dice textualmente que esa paciente <b>siente vergüenza</b>. Pedirle que escriba «ME PASA» debajo de una publicación pública es pedirle que lo cuente delante de sus conocidos, de su cuñada y de la mamá del colegio. No lo va a hacer. Y el silencio en los comentarios se interpreta como desinterés cuando en realidad es pudor.</p>
    <p>Por eso <b>toda la comunicación de suelo pélvico de diciembre va a mensaje directo y a pauta</b>, nunca a comentario público. El contenido se diseña para guardarse en silencio y abrir una conversación privada. Es el mismo contenido con otra puerta, y es la diferencia entre medir cero y medir de verdad.</p>
  </div>
  <div class="g2">
    <div class="caja"><b>Lo que sí pide comentario</b>
      <p>Cuello, espalda, tiempo y las creencias sobre ejercicios de internet. Son los cuatro ángulos con mejor tasa de comentarios del año —entre 9,7 y 14,4 por cada mil de alcance— y nadie siente vergüenza de admitir que le duele el cuello.</p></div>
    <div class="caja"><b>Lo que va por privado</b>
      <p>Suelo pélvico, incontinencia y el bono de regalo. Los dos primeros por pudor; el tercero porque la compra de un regalo es una conversación con preguntas, y esas preguntas se hacen en el mensaje directo.</p></div>
  </div>
</section>

<section>
  <div class="sh"><hr class="gr"><h2>El mes completo</h2>
  <p>Nueve publicaciones: las siete del plan más los dos artes de temporada, que van aparte y no consumen ninguno de los siete espacios.</p></div>
  <div class="cal">{cal}</div>
  <div class="caja" style="margin-top:16px"><b>Por qué este orden</b>
    <p>Las tres primeras piezas forman un solo arco sobre suelo pélvico: el 1 se muestra lo que la máquina ve, el 4 se derriban los mitos y se dice por primera vez que también le pasa a los hombres, y el 9 se abre la línea masculina. Cada una recoge a quien dudó con la anterior.</p>
    <p>El 12 y el 16 son las piezas de alcance: el autodiagnóstico y el video de diez segundos. El 19 entra la venta de temporada, con refuerzo en historias hasta el 23. El 24 y el 25 Recovery no publica contenido clínico. El cierre va el 28, nunca el 31.</p>
    <p><b>La duración media del mes baja de 44 a 25 segundos.</b> Es el cambio más grande del plan y el que la muestra respalda con más claridad.</p>
    <p>Pero no todo va mudo. El video del 1 lleva voz en off y cierra con Chris a cámara, porque un equipo nuevo no se vende sin que alguien del equipo dé la cara. De esa misma grabación sale un montaje corto y sin voz para la pauta en frío: <b>un rodaje, dos versiones, cada una para lo que sirve.</b></p>
  </div>
</section>

<section>
  <div class="sh"><hr class="gr"><h2>Los cuatro videos</h2>
  <p>Guion completo, escena por escena, con lo que se ve, lo que se dice y el texto en pantalla. La maqueta muestra el primer fotograma: el gancho es lo único que decide si alguien se queda.</p></div>
  {''.join(video_html(v) for v in VIDEOS)}
</section>

<section>
  <div class="sh"><hr class="gr"><h2>Los tres carruseles</h2>
  <p>Cada lámina con su texto final, en el orden en que se desliza. Los formatos salen del recetario de 37 formatos de carrusel de FÓRMULA 100K.</p></div>
  {''.join(carro_html(c) for c in CARRUSELES)}
</section>

<section>
  <div class="sh"><hr class="gr"><h2>Los dos extras de temporada</h2>
  <p>Artes gráficos, no piezas de contenido. Van fuera de los siete espacios del plan y no llevan guion ni objetivo de conversión: su trabajo es estar presentes los días en que toda la ciudad saluda.</p></div>
  <div class="g2">{extras}</div>
</section>

<section>
  <div class="sh"><hr class="gr"><h2>Cómo vende este mes</h2>
  <p>Las siete piezas piden algo. No hay ninguna que termine en «gracias por vernos»: cinco piden agendar una valoración, una pide comprar el bono y una entrega una guía que a su vez pide la cita.</p></div>
  <div class="cal" style="margin-bottom:18px">
    <div class="crow hd" style="grid-template-columns:150px 1fr"><span>Pieza</span><span>Qué pide</span></div>
    {pedidos}
  </div>
  <div class="g2">
    <div class="caja acc"><b>Los tres argumentos de urgencia que da diciembre</b>
      <p><b>1 · El décimo tercero.</b> En Ecuador se paga hasta el 24 de diciembre. Es la semana del año con más liquidez y la única en que la gente compra salud como regalo. El bono existe por eso y cierra el 23.</p>
      <p><b>2 · El cierre de año.</b> Nadie quiere arrastrar al 2027 lo que viene aguantando desde marzo. Es el único mes en que «no lo dejes para el año que viene» no suena a frase de venta: suena a sentido común.</p>
      <p><b>3 · El tiempo.</b> En diciembre hay vacaciones y agenda floja. En enero vuelve la prisa y la excusa cambia de nombre. Eso se dice literal en dos de las piezas.</p></div>
    <div class="caja"><b>Por qué el pedido no es el mismo en todas</b>
      <p>En suelo pélvico el freno no es el precio, es la vergüenza: por eso ahí se pide por privado y lo pide una persona con nombre, no la cuenta.</p>
      <p>En cuello y espalda no hay pudor, así que la puerta puede ser pública y el comentario funciona como primer paso.</p>
      <p>Y en el bono el freno es la duda operativa —hasta cuándo vale, para quién sirve—, por eso ese carrusel es literalmente un listado de objeciones respondidas.</p>
      <p style="margin-top:9px"><b>Una pieza que pide lo que su audiencia no está dispuesta a dar no convierte, aunque tenga un millón de vistas.</b></p></div>
  </div>
</section>

<section>
  <div class="sh"><hr class="gr"><h2>Cómo vamos a saber si funcionó</h2>
  <p>Diciembre es el primer mes de la historia de la cuenta con inversión publicitaria. Sin un número de retorno, esa inversión no se puede defender en enero.</p></div>
  <ol class="pasos">
    <li><b>Dos puertas separadas y medibles.</b> La palabra <b>GUÍA</b> en comentarios para los temas sin pudor, y el mensaje directo para suelo pélvico y el bono. Son dos canales distintos a propósito: así sabemos qué tema entra por dónde.</li>
    <li><b>Una pregunta en WhatsApp.</b> «¿Cómo nos encontró?», con opciones fijas, antes de agendar. Tres segundos y resuelve la atribución.</li>
    <li><b>Una etiqueta en el Google Calendar.</b> El título del evento arranca con IG, FB, WEB o REC. El canal viaja pegado a la cita sin que nadie tenga que acordarse después.</li>
    <li><b>La hoja de registro.</b> Google Sheets conectado al calendario, con su tablero. Lo entregamos armado y está incluido en el plan.</li>
  </ol>
  <div class="caja idea" style="margin-top:20px"><b>El número que queremos tener el 31</b>
    <p>Cuántos contactos entraron, cuántos se volvieron cita, cuántos llegaron, cuánto costó cada uno y qué pieza los trajo. <b>Con eso, enero se decide con datos y no con intuición.</b></p></div>
</section>

<section>
  <div class="sh"><hr class="gr"><h2>Qué necesitamos para producir</h2>
  <p>Seis definiciones. Las tres primeras bloquean la grabación de la primera semana.</p></div>
  <div class="g2">
    <div class="caja"><b>Bloquea el video del 1 de diciembre</b>
      <p><b>1 · La fecha exacta de instalación de la máquina</b> y media hora para grabarla el mismo día, con luz de tarde.</p>
      <p><b>2 · La ficha técnica en lenguaje humano:</b> qué hace, cuántos minutos dura la sesión, cuántas sesiones se recomiendan y si la paciente permanece vestida.</p>
      <p><b>3 · Validación clínica de las cifras</b> del video y del carrusel. Sin respaldo, se quitan y se reemplazan por formulaciones cualitativas.</p></div>
    <div class="caja"><b>Bloquea el resto del mes</b>
      <p><b>4 · El bono de regalo:</b> cuántas sesiones incluye, a qué precio y hasta cuándo se puede usar.</p>
      <p><b>5 · Permisos de imagen por escrito</b> si se quiere incluir pacientes reales en el video de cierre. Se piden con dos semanas de anticipación.</p>
      <p><b>6 · Quién llena la hoja de registro</b> y el visto bueno para hacer la pregunta en WhatsApp.</p></div>
  </div>
  <div class="nota" style="margin-top:18px"><b>Sobre este documento</b> Las piezas de diciembre son una primera propuesta, construida sobre los datos de los once meses anteriores. Las afinamos juntos en la próxima reunión: lo que está aquí es el punto de partida, no el cierre.</div>
</section>

<footer><div>Pro Motion Sport Marketing · Plan de contenido Recovery · diciembre 2026<br>
Metodología FÓRMULA 100K · 35 estructuras de guion y 37 formatos de carrusel</div></footer>
</div>
<script>
(()=>{{
  const R=document.documentElement, cla=document.getElementById("t-cla"), osc=document.getElementById("t-osc");
  const pon=t=>{{ R.setAttribute("data-theme",t);
    cla.setAttribute("aria-pressed",t==="light"); osc.setAttribute("aria-pressed",t==="dark");
    try{{localStorage.setItem("recovery-dic-tema",t);}}catch(e){{}} }};
  let g="light"; try{{g=localStorage.getItem("recovery-dic-tema")||"light";}}catch(e){{}}
  pon(g==="dark"?"dark":"light");
  cla.addEventListener("click",()=>pon("light")); osc.addEventListener("click",()=>pon("dark"));
}})();
</script>
</body>
</html>
"""

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
with io.open(out, "w", encoding="utf-8") as f:
    f.write(HTML)
print("escrito:", out, len(HTML), "bytes")
