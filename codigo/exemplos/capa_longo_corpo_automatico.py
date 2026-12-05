"""Capa 1280x720 do vídeo longo 10 coisas que seu corpo faz sem você perceber. Uso: python3 capa_longo_corpo_automatico.py capa.jpg"""
import sys
from PIL import Image, ImageDraw
import motor_longo as ML
from motor_longo import fnt, AMARELO, ESCURO
from maia import maia_pose
import video_ciclo_nasal as cn
img = ML.degrade((130, 40, 70), (25, 8, 20))
d = ImageDraw.Draw(img, "RGBA"); ML.estrelas(d, 1.0)
ML.painel_vertical(img, dict(vert=cn.g_nariz, fundo=((110, 40, 60), (30, 10, 18)), recorte=(455, 1290)), 3.0, 3.0, caixa=(1150, 120, 1890, 1000))
d = ImageDraw.Draw(img, "RGBA")
d.text((70, 250), "UMA NARINA", font=fnt(150), fill=(255, 255, 255), anchor="lm", stroke_width=14, stroke_fill=ESCURO)
d.text((70, 450), "DESCANSA", font=fnt(185), fill=AMARELO, anchor="lm", stroke_width=16, stroke_fill=ESCURO)
d.rounded_rectangle([70, 620, 1000, 740], 30, fill=(230, 40, 60), outline=ESCURO, width=6)
d.text((535, 680), "+ 9 COISAS QUE SEU CORPO FAZ SOZINHO", font=fnt(40), fill="white", anchor="mm")
m = maia_pose(1.2, 0.6, escala=0.40)
img.alpha_composite(m, (560, 1080 - m.height + 30))
img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=90)
