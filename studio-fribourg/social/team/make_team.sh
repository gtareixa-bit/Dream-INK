#!/usr/bin/env bash
# 1) fotos en photos/  2) editar team.json  3) ./make_team.sh  -> out/<idioma>/*.jpg (1080x1920 historias, 1080x1440 posts)
set -e; cd "$(dirname "$0")"
[ -f _placeholder.jpg ] || python3 - <<'P'
from PIL import Image, ImageDraw
im=Image.new('RGB',(1080,1350),(20,19,17));d=ImageDraw.Draw(im)
for y in range(1350): d.line([(0,y),(1080,y)],fill=(int(24+14*y/1350),int(22+12*y/1350),int(19+8*y/1350)))
d.ellipse([340,330,740,730],fill=(46,42,34));d.ellipse([190,760,890,1500],fill=(46,42,34))
im.save('_placeholder.jpg',quality=90)
P
rm -rf _html "${1:-out}"; python3 build_team.py; node render_team.js "${1:-out}"; echo "listo -> ${1:-out}/"
