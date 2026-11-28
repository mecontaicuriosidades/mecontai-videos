"""Capa 1280x720 do vídeo longo 8 segredos do seu corpo. Uso: python3 capa_longo_segredos_corpo.py capa.jpg"""
import sys
from PIL import Image, ImageDraw
import motor_longo as ML
from motor_longo import fnt, AMARELO, ESCURO
from maia import maia_pose
import video_rabo_embriao as re_
img = ML.degrade((110, 30, 80), (20, 5, 25))
d = ImageDraw.Draw(img, "RGBA"); ML.estrelas(d, 1.0)
ML.painel_vertical(img, dict(vert=re_.g_rabo, fundo=((90, 30, 70), (25, 8, 22)), recorte=(330, 1400)), 3.0, 3.0, caixa=(1040, 60, 1890, 1020))
d = ImageDraw.Draw(img, "RGBA")
d.text((70, 260), "VOCÊ JÁ", font=fnt(200), fill=(255, 255, 255), anchor="lm", stroke_width=14, stroke_fill=ESCURO)
d.text((70, 490), "TEVE RABO", font=fnt(200), fill=AMARELO, anchor="lm", stroke_width=16, stroke_fill=ESCURO)
d.rounded_rectangle([70, 660, 830, 780], 30, fill=(230, 40, 60), outline=ESCURO, width=6)
d.text((450, 720), "+ 7 SEGREDOS DO SEU CORPO", font=fnt(44), fill="white", anchor="mm")
m = maia_pose(1.2, 0.6, escala=0.48)
img.alpha_composite(m, (800, 1080 - m.height + 30))
img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=90)
