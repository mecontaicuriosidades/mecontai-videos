"""Capa 1280x720 do vídeo longo 10 testes pra fazer no seu corpo AGORA. Uso: python3 capa_longo_testes_corpo.py capa.jpg"""
import sys
from PIL import Image, ImageDraw
import motor_longo as ML
from motor_longo import fnt, AMARELO, ESCURO
from maia import maia_pose
import video_dedo_salsicha as ds
img = ML.degrade((150, 40, 80), (30, 8, 25))
d = ImageDraw.Draw(img, "RGBA"); ML.estrelas(d, 1.0)
ML.painel_vertical(img, dict(vert=lambda d, im, t, T: ds.c_salsicha(d, im, t, T), fundo=((130, 40, 70), (35, 10, 20)),
                             recorte=(455, 1290)), 3.0, 3.0, caixa=(1060, 120, 1890, 1000))
d = ImageDraw.Draw(img, "RGBA")
d.text((70, 250), "FAZ O TESTE", font=fnt(150), fill=(255, 255, 255), anchor="lm", stroke_width=14, stroke_fill=ESCURO)
d.text((70, 450), "AGORA!", font=fnt(200), fill=AMARELO, anchor="lm", stroke_width=16, stroke_fill=ESCURO)
d.rounded_rectangle([70, 620, 1000, 740], 30, fill=(230, 40, 60), outline=ESCURO, width=6)
d.text((535, 680), "10 TESTES NO SEU CORPO: O Nº 1 É MÁGICA", font=fnt(38), fill="white", anchor="mm")
m = maia_pose(1.2, 0.6, escala=0.40)
img.alpha_composite(m, (560, 1080 - m.height + 30))
img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=90)
