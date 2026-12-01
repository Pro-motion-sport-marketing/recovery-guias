# -*- coding: utf-8 -*-
"""Plan de contenido · Recovery · diciembre 2026."""
import html, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from datos import (REUNION, DEFINICIONES, CAMPANAS, CAL, VIDEOS,
                   CARRUSELES, EXTRAS, ENERO, REPARTO, EMBUDO, PENDIENTE)

E = lambda t: html.escape(str(t))
BR = lambda t: E(t).replace("\n", "<br>")
P = lambda t: "".join(f"<p>{E(x)}</p>" for x in str(t).split("\n") if x.strip())


def bloque_ojed(x):
    return (f'<div class="ojed">'
            f'<div><i>Objetivo</i>{E(x["obj"])}</div>'
            f'<div><i>Justificación</i>{E(x["jus"])}</div>'
            f'<div><i>Estrategia</i>{E(x["estr"])}</div>'
            + (f'<div><i>Dinámica</i>{E(x["din"])}</div>' if x.get("din") else "")
            + '</div>')


def video_html(v):
    esc = "".join(
        f'<div class="escena"><div class="eh"><span>Escena {i+1}</span>{E(e[0])}</div>'
        f'<dl><dt>Qué se ve</dt><dd>{E(e[1])}</dd>'
        + (f'<dt>Qué se dice</dt><dd class="say">{E(e[2])}</dd>' if e[2] else "")
        + (f'<dt>Texto en pantalla</dt><dd class="ot">{BR(e[3])}</dd>' if e[3] else "")
        + "</dl></div>"
        for i, e in enumerate(v["esc"])
    )
    pri = '<span class="tag pri">Prioridad</span>' if v["pri"] else ""
    return f"""<article class="pieza" id="v{v['n']}">
  <div class="fono">
    <div class="fbg"></div><div class="fid">Video {v['n']}</div>
    <div class="fhook">{E(v['gancho'])}</div>
    <div class="fbar"><i></i></div>
    <div class="fft"><span>0:00 / 0:{v['dur']:02d}</span><img src="assets/recovery-logo.svg" alt=""></div>
  </div>
  <div class="pbody">
    <span class="fechita">{E(v['fecha'])} · {E(v['camp'])}</span>
    <h4>Video {v['n']} · {E(v['t'])}</h4>
    <div class="tags">{pri}<span class="tag">{v['dur']} segundos</span>
      <span class="tag c">{E(v['cta'])}</span></div>
    {bloque_ojed(v)}
    <div class="subt">El guion, escena por escena</div>
    <div class="escenas">{esc}</div>
    <div class="dos">
      <div class="caja"><b>Quién aparece</b>{P(v['quien'])}</div>
      <div class="caja"><b>Música y sonido</b>{P(v['musica'])}</div>
    </div>
    <div class="caja post"><b>Texto del post</b>{P(v['post'])}</div>
    <div class="nec"><b>Qué necesitamos para producirlo</b> {E(v['nec'])}</div>
  </div>
</article>"""


def carro_html(c):
    n = len(c["lam"])
    oro = " oro" if c.get("paleta") == "oro" else ""
    sl = "".join(
        f'<div class="lam l{i%3}{oro}"><span class="lk">Lámina {i+1} de {n}</span>'
        f'<div class="lt">{BR(t)}</div>'
        f'<img class="llg" src="assets/recovery-logo.svg" alt=""></div>'
        for i, t in enumerate(c["lam"])
    )
    pri = '<span class="tag pri">Prioridad</span>' if c["pri"] else ""
    return f"""<article class="pieza caro" id="c{c['n']}">
  <div class="pbody full">
    <span class="fechita">{E(c['fecha'])} · {E(c['camp'])}</span>
    <h4>Carrusel {c['n']} · {E(c['t'])}</h4>
    <div class="tags">{pri}<span class="tag">{n} láminas</span>
      <span class="tag c">{E(c['cta'])}</span></div>
    {bloque_ojed(c)}
    <div class="subt">Las láminas con su texto · desliza →</div>
    <div class="tira" tabindex="0">{sl}</div>
    <div class="caja post"><b>Texto del post</b>{P(c['post'])}</div>
    <div class="nec"><b>Qué necesitamos para producirlo</b> {E(c['nec'])}</div>
  </div>
</article>"""


cal = "".join(
    f'<div class="crow {k}{" pri" if p else ""}"><span class="cd">{E(d)}</span>'
    f'<span class="ct">{ {"v":"Video","c":"Carrusel","p":"Producción"}.get(k,"Extra") }</span>'
    f'<span class="cn">{E(t)}</span></div>'
    for d, k, t, p in CAL
)

defs = "".join(
    f'<div class="hz"><span class="hn">{i+1:02d}</span><div><h5>{E(x["t"])}</h5>'
    f'<p>{x["d"]}</p></div></div>'
    for i, x in enumerate(DEFINICIONES)
)

camps = "".join(
    f'<div class="camp"><span class="et">{E(x["tipo"])}</span><h3>{E(x["nom"])}</h3>'
    f'<p class="cq">{E(x["q"])}</p>'
    f'<div class="cd2"><div><i>Por qué</i>{E(x["por"])}</div>'
    f'<div><i>Cuándo</i>{E(x["cuando"])}</div>'
    f'<div><i>Piezas</i>{E(x["piezas"])}</div></div></div>'
    for x in CAMPANAS
)

reparto = "".join(
    f'<div class="rep"><div class="rl"><span class="rp">{E(x["pieza"])}</span>'
    f'<span class="rr">{E(x["rol"])}</span></div>'
    f'<div class="rc"><div><i>Qué lleva</i>{E(x["lleva"])}</div>'
    f'<div class="no"><i>Qué no lleva</i>{E(x["nolleva"])}</div></div></div>'
    for x in REPARTO
)

embudo = "".join(
    f'<div class="emb"><span class="en">{i+1}</span><div>'
    f'<h5>{E(a)} <em>· {E(b)}</em></h5>'
    f'<blockquote>{E(c)}</blockquote><p>{E(d)}</p></div></div>'
    for i, (a, b, c, d) in enumerate(EMBUDO)
)

pend = "".join(
    f'<div class="caja"><b>{E(a)}</b><p>{E(b)}</p></div>' for a, b in PENDIENTE
)

extras = "".join(
    f'<div class="caja"><span class="fechita">{E(x["fecha"])}</span><h5>{E(x["t"])}</h5>'
    f'<span class="tag">{E(x["tipo"])}</span>{P(x["d"])}<p class="lprop">{E(x["l"])}</p></div>'
    for x in EXTRAS
)

enero = "".join(
    f'<div class="caja"><b>{E(a)}</b><p>{E(b)}</p></div>' for a, b in ENERO
)

CSS = """
:root{
 --negro:#FBFAF7;--carbon:#FFFFFF;--carbon2:#F1EEE8;--borde:rgba(23,23,26,.14);
 --blanco:#17171A;--txt:#2B2926;--txt2:#5E5A54;--txt3:#8B867E;
 --rojo:#C8102E;--ambar:#9A6B00;--azul:#1E6BA8;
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
 --rojo:#F2555F;--ambar:#FFD102;--azul:#8FC0E4;
 --aura1:rgba(228,27,43,.26);--aura2:rgba(244,120,42,.11);
 --sombra:0 26px 60px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.09);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--negro);color:var(--txt);font-family:var(--body);font-size:16px;line-height:1.62;-webkit-font-smoothing:antialiased}
img{max-width:100%}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
.gr{height:3px;width:44px;border:0;border-radius:99px;background:var(--grad);margin:0 0 22px}
.tema{position:fixed;top:14px;right:14px;z-index:60;display:flex;gap:2px;padding:3px;border-radius:99px;
 background:var(--carbon);border:1px solid var(--borde);box-shadow:var(--sombra)}
.tema button{width:34px;height:30px;border:0;border-radius:99px;background:none;color:var(--txt3);cursor:pointer;
 display:flex;align-items:center;justify-content:center;padding:0}
.tema button svg{width:16px;height:16px}
.tema button[aria-pressed="true"]{background:var(--grad);color:#17171A}

.hero{position:relative;overflow:hidden;background:var(--negro);padding:40px 0 0;color-scheme:light}
.hero .aura{position:absolute;right:-8%;top:-10%;width:min(70%,760px);aspect-ratio:1;pointer-events:none;
 background:radial-gradient(closest-side,var(--aura1),var(--aura2) 48%,transparent 72%)}
.top{display:flex;align-items:center;gap:12px;flex-wrap:wrap;position:relative}
.top img{width:62px}
.top .marca{font-family:var(--display);font-stretch:80%;font-weight:800;font-size:21px;letter-spacing:.05em;
 text-transform:uppercase;color:var(--blanco);line-height:1}
.top .et{font-family:var(--mono);font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:var(--txt3);
 padding-left:14px;border-left:1px solid var(--borde)}
.hgrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(280px,.6fr);gap:48px;align-items:center;padding:52px 0 56px;position:relative}
h1{font-family:var(--display);font-stretch:76%;font-weight:860;font-size:clamp(34px,5vw,58px);line-height:1.02;
 margin:0 0 18px;text-transform:uppercase;color:var(--blanco);letter-spacing:-.012em}
.hsub{font-size:clamp(17px,2vw,21px);line-height:1.42;color:var(--txt);margin:0 0 24px;max-width:34ch}
.hsub b{color:var(--blanco);font-weight:600}
.hnota{font-size:13.8px;color:var(--txt3);line-height:1.6;padding-top:18px;border-top:1px solid var(--borde);max-width:46ch;margin:0}
.hfoto{margin:0;border-radius:18px;overflow:hidden;aspect-ratio:4/5;box-shadow:var(--sombra)}
.hfoto img{width:100%;height:100%;object-fit:cover;object-position:52% 72%;display:block}

.tirawrap{background:var(--carbon);border-top:1px solid var(--borde);border-bottom:1px solid var(--borde)}
.tira2{max-width:1080px;margin:0 auto;padding:0 20px;display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr))}
.tira2>div{padding:20px 22px;border-left:1px solid var(--borde)}
.tira2>div:first-child{border-left:0}
.tira2 .k{font-family:var(--mono);font-size:9px;letter-spacing:.15em;text-transform:uppercase;color:var(--txt3);display:block}
.tira2 b{font-family:var(--display);font-stretch:74%;font-weight:900;font-size:30px;line-height:1.1;display:block;color:var(--blanco);margin:5px 0 2px}
.tira2 b.g{background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.tira2 .nn{font-size:12px;color:var(--txt3);display:block;line-height:1.4}

section{padding:62px 0 10px}
.sh{margin-bottom:26px}
.sh h2{font-family:var(--display);font-stretch:78%;font-weight:860;text-transform:uppercase;
 font-size:clamp(25px,3.4vw,38px);line-height:1.05;margin:0 0 10px;color:var(--blanco);letter-spacing:-.01em}
.sh p{margin:0;color:var(--txt2);max-width:64ch;font-size:15.5px}

.caja{background:var(--carbon);border:1px solid var(--borde);border-radius:4px;padding:18px 20px}
.caja>b:first-child{font-family:var(--mono);font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;
 color:var(--txt3);display:block;margin-bottom:9px;font-weight:600}
.caja p{margin:0 0 9px;font-size:14.4px;color:var(--txt2);line-height:1.6}
.caja p:last-child{margin:0}
.caja.post p{color:var(--txt);white-space:pre-line}
.caja h5{font-family:var(--display);font-stretch:82%;font-weight:840;text-transform:uppercase;font-size:17px;margin:4px 0 9px;color:var(--blanco)}
.lprop{color:var(--txt)!important;font-style:italic}
.dos{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px;margin-top:16px}
.g2{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:16px}

/* campañas */
.camps{display:grid;grid-template-columns:repeat(auto-fit,minmax(330px,1fr));gap:18px}
.camp{background:var(--carbon);border:1px solid var(--borde);border-top:4px solid transparent;
 border-image:var(--grad) 1;border-image-slice:1;padding:22px 24px}
.camp .et{font-family:var(--mono);font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--rojo);display:block}
.camp h3{font-family:var(--display);font-stretch:78%;font-weight:860;text-transform:uppercase;font-size:27px;
 line-height:1.05;margin:8px 0 10px;color:var(--blanco)}
.camp .cq{font-size:15.4px;color:var(--txt);margin:0 0 16px;line-height:1.5}
.cd2 div{padding:11px 0;border-top:1px solid var(--borde);font-size:13.8px;color:var(--txt2);line-height:1.55}
.cd2 i{display:block;font-family:var(--mono);font-size:8.5px;letter-spacing:.13em;text-transform:uppercase;
 color:var(--txt3);font-style:normal;margin-bottom:3px}

/* definiciones */
.hz{display:grid;grid-template-columns:52px minmax(0,1fr);gap:18px;padding:20px 0;border-bottom:1px solid var(--borde)}
.hz:last-child{border-bottom:0}
.hn{font-family:var(--display);font-stretch:74%;font-weight:900;font-size:32px;line-height:1;
 background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.hz h5{font-family:var(--display);font-stretch:82%;font-weight:840;font-size:19px;line-height:1.2;margin:0 0 8px;color:var(--blanco);text-transform:none}
.hz p{margin:0;font-size:14.6px;color:var(--txt2);line-height:1.62}
.hz b{color:var(--blanco)}

/* calendario */
.cal{border:1px solid var(--borde);border-radius:4px;overflow:hidden;background:var(--carbon)}
.crow{display:grid;grid-template-columns:86px 96px 1fr;gap:12px;align-items:center;
 padding:13px 16px;border-bottom:1px solid var(--borde);font-size:14.4px}
.crow:last-child{border-bottom:0}
.crow .cd{font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--txt2)}
.crow .ct{font-family:var(--mono);font-size:9px;letter-spacing:.12em;text-transform:uppercase;
 padding:3px 8px;border-radius:99px;text-align:center;border:1px solid var(--borde);color:var(--txt3)}
.crow.v .ct{color:var(--rojo);border-color:color-mix(in srgb,var(--rojo) 45%,transparent);background:color-mix(in srgb,var(--rojo) 11%,transparent);font-weight:700}
.crow.c .ct{color:var(--ambar);border-color:color-mix(in srgb,var(--ambar) 40%,transparent);background:color-mix(in srgb,var(--ambar) 12%,transparent);font-weight:700}
.crow.p .ct{color:var(--azul);border-color:color-mix(in srgb,var(--azul) 40%,transparent);background:color-mix(in srgb,var(--azul) 10%,transparent);font-weight:700}
.crow .cn{color:var(--txt)}
.crow.pri{background:color-mix(in srgb,var(--rojo) 6%,transparent)}
.crow.x .cn{color:var(--txt3)}

/* piezas */
.pieza{display:grid;grid-template-columns:250px minmax(0,1fr);gap:30px;margin:0 0 50px;align-items:start}
.pieza.caro{grid-template-columns:1fr}
.pbody{min-width:0}
.fechita{font-family:var(--mono);font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--rojo);display:block;margin-bottom:7px}
.pieza h4{font-family:var(--display);font-stretch:78%;font-weight:860;text-transform:uppercase;
 font-size:clamp(21px,2.6vw,28px);line-height:1.08;margin:0 0 13px;color:var(--blanco)}
.tags{display:flex;flex-wrap:wrap;gap:7px;margin-bottom:18px}
.tag{font-family:var(--mono);font-size:9px;letter-spacing:.1em;text-transform:uppercase;
 padding:4px 9px;border:1px solid var(--borde);border-radius:99px;color:var(--txt3)}
.tag.c{border-color:color-mix(in srgb,var(--azul) 45%,transparent);color:var(--azul)}
.tag.pri{border:0;background:var(--grad);color:#17171A;font-weight:700}

/* objetivo · justificación · estrategia · dinámica */
.ojed{display:grid;grid-template-columns:repeat(auto-fit,minmax(255px,1fr));gap:1px;background:var(--borde);
 border:1px solid var(--borde);border-radius:4px;overflow:hidden}
.ojed>div{background:var(--carbon);padding:15px 17px;font-size:14.2px;color:var(--txt2);line-height:1.58}
.ojed i{display:block;font-family:var(--mono);font-size:9px;letter-spacing:.14em;text-transform:uppercase;
 color:var(--rojo);font-style:normal;margin-bottom:6px;font-weight:600}

.fono{position:sticky;top:18px;aspect-ratio:9/16;border-radius:20px;overflow:hidden;
 background:#111;box-shadow:0 20px 50px rgba(0,0,0,.4),0 0 0 1px rgba(23,23,26,.14)}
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
 margin:24px 0 11px;padding-bottom:8px;border-bottom:1px solid var(--borde)}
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
.caja.post{margin-top:16px}
.nec{margin-top:14px;font-size:13.6px;color:var(--txt2);line-height:1.58;padding:13px 15px;
 background:color-mix(in srgb,var(--ambar) 9%,transparent);
 border:1px solid color-mix(in srgb,var(--ambar) 30%,transparent);border-left:3px solid var(--ambar);border-radius:4px}
.nec b{font-family:var(--mono);font-size:9px;letter-spacing:.12em;text-transform:uppercase;color:var(--ambar);
 display:block;margin-bottom:5px;font-weight:600}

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
.lam.oro,.lam.oro:first-child,.lam.oro:last-child{background:#0C0C0D}
.lam.oro .lt{color:#F3EFE6}
.lam.oro:first-child{background:linear-gradient(160deg,#161310,#0a0a0b)}
.lam.oro:first-child .lt,.lam.oro:last-child .lt{color:#D9B36A}
.lam.oro:last-child{background:linear-gradient(160deg,#141109,#0a0a0b)}
.lam.oro{border-color:rgba(217,179,106,.34)}
.lam.oro .lk{color:rgba(217,179,106,.72)}
.lk{position:absolute;top:11px;left:15px;font-family:var(--mono);font-size:8px;letter-spacing:.13em;
 text-transform:uppercase;color:rgba(255,255,255,.5)}
.lt{font-family:var(--display);font-stretch:84%;font-weight:600;font-size:13.2px;line-height:1.38;color:#fff}
.llg{position:absolute;bottom:12px;right:14px;width:24px;opacity:.65}

/* reparto de información */
.rep{display:grid;grid-template-columns:200px minmax(0,1fr);gap:20px;padding:18px 0;border-bottom:1px solid var(--borde)}
.rep:last-child{border-bottom:0}
.rp{display:block;font-family:var(--display);font-stretch:82%;font-weight:840;text-transform:uppercase;
 font-size:16px;line-height:1.15;color:var(--blanco)}
.rr{display:block;font-family:var(--mono);font-size:9px;letter-spacing:.13em;text-transform:uppercase;
 color:var(--rojo);margin-top:5px}
.rc{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.rc div{font-size:14.2px;color:var(--txt2);line-height:1.56}
.rc i{display:block;font-family:var(--mono);font-size:8.5px;letter-spacing:.13em;text-transform:uppercase;
 color:var(--txt3);font-style:normal;margin-bottom:4px}
.rc .no{opacity:.82;padding-left:13px;border-left:2px solid var(--borde)}

/* embudo */
.emb{display:grid;grid-template-columns:40px minmax(0,1fr);gap:16px;margin-bottom:18px}
.en{width:34px;height:34px;border-radius:50%;background:var(--grad);color:#17171A;
 font-family:var(--mono);font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center}
.emb h5{font-family:var(--display);font-stretch:82%;font-weight:840;text-transform:uppercase;font-size:16px;
 margin:4px 0 10px;color:var(--blanco)}
.emb h5 em{font-style:normal;font-family:var(--mono);font-size:9.5px;letter-spacing:.12em;color:var(--txt3);text-transform:uppercase}
.emb blockquote{margin:0 0 9px;padding:14px 16px;background:var(--carbon);border:1px solid var(--borde);
 border-left:3px solid var(--azul);border-radius:4px;font-size:14.4px;color:var(--txt);line-height:1.58}
.emb p{margin:0;font-size:13.6px;color:var(--txt3);line-height:1.55}

.pasos{counter-reset:pp;list-style:none;padding:0;margin:0}
.pasos li{counter-increment:pp;position:relative;padding:0 0 0 40px;margin:15px 0;font-size:14.8px;color:var(--txt2);line-height:1.6}
.pasos li::before{content:counter(pp);position:absolute;left:0;top:0;width:26px;height:26px;border-radius:50%;
 background:var(--grad);color:#17171A;font-family:var(--mono);font-size:11px;font-weight:700;
 display:flex;align-items:center;justify-content:center}
.pasos li b{color:var(--blanco)}
footer{border-top:1px solid var(--borde);margin-top:70px;padding:28px 0 60px;color:var(--txt3);font-size:13px}

@media(max-width:860px){
 .rep{grid-template-columns:1fr;gap:12px}
 .hgrid{grid-template-columns:1fr;gap:28px;padding:30px 0 34px}
 .hfoto{max-width:320px;margin:0 auto}
 .pieza{grid-template-columns:1fr;gap:20px}
 .fono{position:relative;top:0;max-width:250px;margin:0 auto}
 .escena dl{grid-template-columns:1fr;gap:2px 0}
 .escena dt{padding-top:7px}
 .crow{grid-template-columns:76px 86px;row-gap:6px}
 .crow .cn{grid-column:1/-1}
 .hz{grid-template-columns:1fr;gap:6px;padding:18px 0}
 .hn{font-size:26px}
}
"""

HTML = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Recovery · Plan de contenido de diciembre 2026</title>
<meta name="description" content="Dos campañas, siete piezas y la producción de diciembre, con objetivo, justificación, estrategia y guion de cada contenido.">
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
        <h1>Dos campañas<br>y un mes corto</h1>
        <p class="hsub"><b>Regala Salud</b> y el <b>Plan Anual Deportivo</b>. Todo lo que se publica en diciembre sostiene una de las dos.</p>
        <p class="hsub" style="font-size:16px;color:var(--txt2);margin-bottom:0">Actualizado con el brief comercial de Regala Salud.</p>
        <p class="hnota">Reformulado sobre la reunión del {E(REUNION)}. Cada pieza va con su objetivo, su justificación, la estrategia, la dinámica y el guion completo. Al final, las fechas de producción y lo que necesitamos de ustedes.</p>
      </div>
      <figure class="hfoto"><img src="assets/equipo-portada-45.webp" alt="Equipo de fisioterapeutas de Recovery"></figure>
    </div>
  </div>
</div>

<div class="tirawrap"><div class="tira2">
  <div><span class="k">Campañas</span><b>2</b><span class="nn">Regala Salud · Plan Anual</span></div>
  <div><span class="k">Piezas del plan</span><b class="g">7</b><span class="nn">4 videos · 3 carruseles</span></div>
  <div><span class="k">Inversión en pauta</span><b>$0</b><span class="nn">Diciembre va 100 % orgánico</span></div>
  <div><span class="k">Regala Salud</span><b>$30 · $39</b><span class="nn">Neck · Back · Relax · 60 min</span></div>
</div></div>

<div class="wrap">

<section>
  <div class="sh"><hr class="gr"><h2>Lo que se definió en la reunión</h2>
  <p>Cinco decisiones que cambian el plan que teníamos. Conviene tenerlas presentes antes de ver las piezas, porque explican por qué el mes se arma así y no de otra forma.</p></div>
  <div>{defs}</div>
</section>

<section>
  <div class="sh"><hr class="gr"><h2>Las dos campañas</h2>
  <p>Diciembre no se organiza por temas sino por ofertas. Cada pieza del mes pertenece a una de estas dos, o es un extra que no consume espacio del plan.</p></div>
  <div class="camps">{camps}</div>
</section>

<section>
  <div class="sh"><hr class="gr"><h2>Cómo se reparte la información</h2>
  <p>Regala Salud tiene tres experiencias, tres precios, dos formatos y cuatro condiciones. Todo eso no cabe en una pieza, y meterlo en el video sería la forma más rápida de que no se recuerde nada. Cada dato tiene un sitio.</p></div>
  <div>{reparto}</div>
  <div class="nec" style="margin-top:20px"><b>La regla</b> El video instala, el carrusel informa, el mensaje directo cierra y las historias apuran. Cuando una pieza intenta hacer el trabajo de otra, las dos pierden.</div>
</section>

<section>
  <div class="sh"><hr class="gr"><h2>El embudo de respuestas</h2>
  <p>Es donde se cierra la venta, y el brief ya trae los textos escritos. Van cargados en las respuestas automáticas antes del viernes 4, porque de nada sirve que el video traiga mensajes si del otro lado nadie contesta en el momento.</p></div>
  <div>{embudo}</div>
</section>

<section>
  <div class="sh"><hr class="gr"><h2>El mes completo</h2>
  <p>Siete piezas del plan, dos días de producción y los extras. Los extras —saludos, historias y destacadas— van fuera de la cuenta mensual.</p></div>
  <div class="cal">{cal}</div>
</section>

<section>
  <div class="sh"><hr class="gr"><h2>Los cuatro videos</h2>
  <p>Cada uno con su objetivo, por qué existe, cómo lo abordamos y el guion escena por escena con lo que se ve, lo que se dice y el texto en pantalla.</p></div>
  {''.join(video_html(v) for v in VIDEOS)}
</section>

<section>
  <div class="sh"><hr class="gr"><h2>Los tres carruseles</h2>
  <p>Cada carrusel complementa una campaña: resuelve el detalle que el video no alcanza a dar y queda guardado para cuando la persona decide.</p></div>
  {''.join(carro_html(c) for c in CARRUSELES)}
</section>

<section>
  <div class="sh"><hr class="gr"><h2>Los extras</h2>
  <p>No cuentan dentro de las siete piezas del plan y no llevan guion de conversión. Son los saludos de temporada, las historias de refuerzo y el trabajo de destacadas.</p></div>
  <div class="g2">{extras}</div>
</section>

<section>
  <div class="sh"><hr class="gr"><h2>Producción y medición</h2>
  <p>Dos fechas de grabación y una sola vía de medición. Las dos cosas tienen que quedar cerradas esta semana.</p></div>
  <ol class="pasos">
    <li><b>Miércoles 2, 14:00 · Regala Salud.</b> Una hora u hora y media. Sale el video 1 y el material del carrusel 1. Objetivo: publicar el viernes 4 por la mañana.</li>
    <li><b>Sábado 12 · producción de imágenes.</b> Tres horas, uniformes nuevos. De aquí salen las fotos de la web, el folleto corporativo, la biblioteca por especialidad, las cápsulas de destacadas y las presentaciones del equipo. Es la producción que alimenta todo el primer trimestre.</li>
    <li><b>Plan Anual · fecha por confirmar.</b> Depende del acceso a SmartFit. Si se consigue, se graba allá; si no, en la clínica con tomas de apoyo del gimnasio.</li>
    <li><b>Testimonios de deportistas · sobre la marcha.</b> Se graban a los deportistas que vayan viniendo durante el mes. Con cuatro alcanza para el video 3; con ocho salen dos videos.</li>
    <li><b>La medición.</b> La pregunta «¿cómo nos conoció?» entra en el consentimiento informado que arma Jaime. La clínica recopila de dónde vienen los pacientes nuevos y con eso calculamos el costo de adquisición.</li>
  </ol>
</section>

<section>
  <div class="sh"><hr class="gr"><h2>Pendiente de aprobación</h2>
  <p>El brief es explícito: es un documento comercial, no una autorización de publicación. Estas cuatro cosas tienen que quedar cerradas antes del miércoles 2.</p></div>
  <div class="g2">{pend}</div>
</section>

<section>
  <div class="sh"><hr class="gr"><h2>Qué sigue en enero y febrero</h2>
  <p>Para que diciembre no se produzca aislado: estas cuatro líneas ya están definidas y condicionan lo que grabamos este mes.</p></div>
  <div class="g2">{enero}</div>
</section>

<footer><div>Pro Motion Sport Marketing · Plan de contenido Recovery · diciembre 2026<br>
Reformulado sobre la reunión del {E(REUNION)}</div></footer>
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
