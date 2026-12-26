"""Capa 1280x720 do vídeo longo "10 bichos com superpoderes". Uso: python3 capa_longo_bichos_superpoderes.py capa.jpg"""
import sys
from PIL import Image, ImageDraw
import motor_longo as ML
from motor_longo import fnt, AMARELO, ESCURO
from maia import maia_pose
import video_lapa as la
img = ML.degrade((20, 60, 120), (5, 10, 35))
d = ImageDraw.Draw(img, "RGBA"); ML.estrelas(d, 1.0)
ML.painel_vertical(img, dict(vert=la.g_adivinha, fundo=(la.F1, la.F2), recorte=(455, 1290)), 2.5, 2.5,
                   caixa=(1110, 110, 1890, 940))
d = ImageDraw.Draw(img, "RGBA")
d.text((70, 250), "BICHOS COM", font=fnt(135), fill=(255, 255, 255), anchor="lm", stroke_width=14, stroke_fill=ESCURO)
d.text((70, 450), "SUPER", font=fnt(230), fill=AMARELO, anchor="lm", stroke_width=16, stroke_fill=ESCURO)
d.text((70, 630), "PODERES", font=fnt(150), fill=AMARELO, anchor="lm", stroke_width=14, stroke_fill=ESCURO)
d.rounded_rectangle([70, 760, 830, 880], 30, fill=(230, 40, 60), outline=ESCURO, width=6)
d.text((450, 820), "VOCÊ ACERTA O #1?", font=fnt(60), fill="white", anchor="mm")
m = maia_pose(1.2, 0.6, escala=0.5)
img.alpha_composite(m, (790, 1080 - m.height + 30))
img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=90)
