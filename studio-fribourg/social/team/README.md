# Plantillas con fotos reales del equipo (5 idiomas)
1. Copia las fotos en `photos/` — nombre = `slug` de `team.json` (ej. `persona-1.jpg`), `equipo.jpg` (grupal), `trabajo-1.jpg` (tatuajes).
   Mejor: vertical (3:4 o 4:5), cara en el tercio superior, buena luz, fondo limpio, mín. 1500 px de alto.
2. Edita `team.json`: nombre, rol (`tattoo_artist`, `piercer`, `apprentice`, `manager`, `reception`, `owner` o texto propio por idioma) y `focus` (encuadre).
3. `./make_team.sh` → `out/<fr|de|es|pt|en>/`:
   - `story-meet-<slug>-xx.jpg` historia 1080×1920 «L'équipe» (foto a pantalla completa)
   - `post-meet-<slug>-xx.jpg` post 1080×1440 retrato enmarcado
   - `post-group-xx.jpg` / `story-group-xx.jpg` foto de equipo «Même équipe. Autre niveau.»
   - `story-work<N>-xx.jpg` historia de trabajo nuevo «Par <artista>»
`_ejemplo/` = muestra con foto-marcador (no son personas reales). Pide permiso a cada persona antes de publicar su foto.
