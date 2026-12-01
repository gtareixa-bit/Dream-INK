#!/usr/bin/env python3
"""Plantillas con fotos reales del equipo -> HTML (5 idiomas). Uso: python3 build_team.py  (lo llama make_team.sh)"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "_src"))
from build import BASE_CSS, dust
R = pathlib.Path(__file__).resolve().parent
H = R / "_html"; H.mkdir(exist_ok=True)
PH = R / "photos"; PH.mkdir(exist_ok=True)
FONTS = "../../../brand/fonts"; LOGO = "../../../web/assets/logo-monogram.png"
LANGS = ["fr", "de", "es", "pt", "en"]
TXT = {
 "fr": dict(team="L'équipe", same="Même équipe", lvl="Autre niveau", tag="Même équipe · Autre niveau", loc="Fribourg", work="Nouveau travail", by="Par", book="Réserver · lien en bio"),
 "de": dict(team="Das Team", same="Gleiches Team", lvl="Neues Niveau", tag="Gleiches Team · Neues Niveau", loc="Freiburg", work="Neue Arbeit", by="Von", book="Buchen · Link in der Bio"),
 "es": dict(team="El equipo", same="Mismo equipo", lvl="Otro nivel", tag="Mismo equipo · Otro nivel", loc="Friburgo", work="Nuevo trabajo", by="Por", book="Reservar · enlace en la bio"),
 "pt": dict(team="A equipa", same="Mesma equipa", lvl="Outro nível", tag="Mesma equipa · Outro nível", loc="Friburgo", work="Novo trabalho", by="Por", book="Marcar · link na bio"),
 "en": dict(team="The team", same="Same team", lvl="Next level", tag="Same team · Next level", loc="Fribourg", work="New work", by="By", book="Book · link in bio"),
}
ROLES = {
 "tattoo_artist": dict(fr="Artiste tatoueur", de="Tattoo-Artist", es="Artista del tatuaje", pt="Artista de tatuagem", en="Tattoo artist"),
 "piercer": dict(fr="Pierceur", de="Piercer", es="Piercer", pt="Piercer", en="Piercer"),
 "apprentice": dict(fr="Apprenti", de="Lehrling", es="Aprendiz", pt="Aprendiz", en="Apprentice"),
 "manager": dict(fr="Direction", de="Leitung", es="Dirección", pt="Direção", en="Studio manager"),
 "reception": dict(fr="Accueil", de="Empfang", es="Recepción", pt="Receção", en="Front desk"),
 "owner": dict(fr="Fondateur", de="Gründer", es="Fundador", pt="Fundador", en="Founder"),
}
CSS = BASE_CSS + f"""
@font-face{{font-family:Playfair;font-weight:500;src:url({FONTS}/playfair-display-latin-500-normal.woff2)}}
@font-face{{font-family:Playfair;font-weight:700;src:url({FONTS}/playfair-display-latin-700-normal.woff2)}}
.s{{position:relative;overflow:hidden;background:#09090a}}.story{{width:1080px;height:1920px}}.post{{width:1080px;height:1440px}}
body{{margin:0}}.ph{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.frame{{position:absolute;inset:52px;border:2px solid rgba(212,169,90,.65)}}
.c{{position:absolute;left:0;right:0;text-align:center;color:#fff;white-space:nowrap}}
.kick{{font:400 30px Montserrat;letter-spacing:.34em;color:#d9b36a;text-transform:uppercase}}
.name{{font:500 120px/1 Playfair;text-transform:uppercase;letter-spacing:-.01em}}
.role{{font:400 40px Montserrat;letter-spacing:.3em;text-transform:uppercase;color:#e0b865}}
.sub{{font:500 44px Montserrat;letter-spacing:.04em;text-transform:uppercase}}
.rule{{position:absolute;left:50%;width:160px;height:2px;transform:translateX(-50%);background:linear-gradient(90deg,transparent,#d4a95a,transparent)}}
.logo{{position:absolute;filter:drop-shadow(0 0 30px rgba(212,169,90,.45))}}
"""
FIT = """<script>document.fonts.ready.then(function(){document.querySelectorAll('.c').forEach(function(e){var n=0;function w(){var r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().width}while(w()>880&&n++<40){e.style.fontSize=(parseFloat(getComputedStyle(e).fontSize)*0.96)+'px'}})})</script>"""
def photo(name):
    p = PH / name
    return f"../photos/{name}" if p.exists() else "../_placeholder.jpg"
def page(fn, kind, body, extra=""):
    (H / fn).write_text(f'<!doctype html><html><meta charset="utf-8"><style>{CSS}</style><div class="s {kind}">{body}{extra}</div>{FIT}</html>', encoding="utf-8")
def role_txt(r, l):
    return r[l] if isinstance(r, dict) else ROLES.get(r, {}).get(l, str(r))
cfg = json.loads((R / "team.json").read_text(encoding="utf-8"))
for l in LANGS:
    t = TXT[l]
    for p in cfg.get("team", []):
        img = photo(p["slug"] + ".jpg"); name = p["name"]; role = role_txt(p["role"], l); fo = p.get("focus", "50% 30%")
        # STORY: persona a pantalla completa
        page(f"story-meet-{p['slug']}-{l}.html", "story",
          f'<img class="ph" src="{img}" style="object-position:{fo}"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,9,11,.55) 0%,rgba(7,9,11,0) 20%,rgba(7,9,11,0) 45%,rgba(7,9,11,.92) 78%,#07090b 100%)"></div>'
          f'<div class="frame"></div><div class="c kick" style="top:150px">Dream Ink · Studio — {t["team"]}</div>'
          f'<div class="c name" style="top:1180px">{name}</div><div class="c role" style="top:1330px">{role}</div><div class="rule" style="top:1410px"></div>'
          f'<div class="c sub" style="top:1450px;font-size:34px;color:#ece4d3">{t["tag"]}</div><img class="logo" src="{LOGO}" style="left:50%;top:1500px;width:70px;transform:translateX(-50%);opacity:0">')
        # POST 3:4: retrato enmarcado
        page(f"post-meet-{p['slug']}-{l}.html", "post",
          f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse 80% 55% at 50% 40%,#1a1710,#09090a 70%)"></div>'
          f'<div style="position:absolute;left:90px;right:90px;top:150px;height:850px;border:2px solid rgba(212,169,90,.7);padding:14px"><img src="{img}" style="width:100%;height:100%;object-fit:cover;object-position:{fo};display:block"></div>'
          f'<div class="c kick" style="top:70px">{t["team"]} · Dream Ink Studio</div><div class="c name" style="top:1060px;font-size:104px">{name}</div><div class="c role" style="top:1190px;font-size:34px">{role}</div>'
          f'<div class="c sub" style="top:1290px;font-size:30px;color:#ece4d3">{t["tag"]}</div><div class="frame" style="inset:36px"></div>')
    if cfg.get("group"):
        img = photo(cfg["group"])
        page(f"post-group-{l}.html", "post",
          f'<img class="ph" src="{img}"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,9,11,.55) 0%,rgba(7,9,11,0) 25%,rgba(7,9,11,0) 50%,rgba(7,9,11,.95) 100%)"></div><div class="frame"></div>'
          f'<div class="c kick" style="top:110px">Dream Ink Studio · {t["loc"]}</div><div class="c name" style="top:1010px;font-size:130px">{t["same"]}.</div>'
          f'<div class="c name gold" style="top:1150px;font-size:130px">{t["lvl"]}.</div>')
        page(f"story-group-{l}.html", "story",
          f'<img class="ph" src="{img}"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,9,11,.6) 0%,rgba(7,9,11,0) 22%,rgba(7,9,11,0) 50%,rgba(7,9,11,.95) 85%)"></div><div class="frame"></div>'
          f'<div class="c kick" style="top:150px">Dream Ink Studio · {t["loc"]}</div><div class="c name" style="top:1190px;font-size:140px">{t["same"]}.</div><div class="c name gold" style="top:1340px;font-size:140px">{t["lvl"]}.</div>')
    for i, w in enumerate(cfg.get("works", []), 1):
        img = photo(w["file"]); by = f'{t["by"]} {w["artist"]}' if w.get("artist") else ""
        page(f"story-work{i}-{l}.html", "story",
          f'<img class="ph" src="{img}"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,9,11,.55) 0%,rgba(7,9,11,0) 18%,rgba(7,9,11,0) 62%,rgba(7,9,11,.92) 88%)"></div><div class="frame"></div>'
          f'<div class="c kick" style="top:150px">{t["work"]}</div><div class="c name" style="top:1290px;font-size:90px">{by}</div><div class="rule" style="top:1410px"></div>'
          f'<div class="c sub" style="top:1450px;font-size:32px;color:#d9b36a">Dream Ink Studio · {t["loc"]}</div>')
print("team html ok:", len(list(H.glob("*.html"))))
