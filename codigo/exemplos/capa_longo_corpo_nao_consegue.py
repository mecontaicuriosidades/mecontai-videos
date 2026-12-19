"""Capa 1280x720 do vídeo longo 10 coisas que seu corpo NÃO consegue fazer. Uso: python3 capa_longo_corpo_nao_consegue.py capa.jpg"""
import sys
from PIL import Image, ImageDraw
import motor_longo as ML
from motor_longo import fnt, AMARELO, ESCURO
from maia import maia_pose
import video_longo_corpo_nao_consegue as v
img = ML.degrade((170, 60, 20), (45, 10, 30))
d = ImageDraw.Draw(img, "RGBA"); ML.estrelas(d, 1.0)


def cena(dd, im, t, T):
    v.n_testa(dd, im, 0.0, T)


ML.painel_vertical(img, dict(vert=cena, fundo=((110, 70, 170), (40, 20, 70)), recorte=(500, 1230), recorte_x=(180, 940)),
                   3.0, 3.0, caixa=(1010, 110, 1890, 1000))
d = ImageDraw.Draw(img, "RGBA")
d.text((60, 210), "SEU CORPO", font=fnt(150), fill=(255, 255, 255), anchor="lm", stroke_width=14, stroke_fill=ESCURO)
d.text((60, 420), "NÃO", font=fnt(260), fill=AMARELO, anchor="lm", stroke_width=18, stroke_fill=ESCURO)
d.text((60, 630), "CONSEGUE", font=fnt(150), fill=(255, 255, 255), anchor="lm", stroke_width=14, stroke_fill=ESCURO)
d.rounded_rectangle([60, 800, 960, 940], 30, fill=(230, 40, 60), outline=ESCURO, width=6)
d.text((510, 870), "10 TESTES: O Nº 1 É PROIBIDO", font=fnt(50), fill="white", anchor="mm")
m = maia_pose(1.2, 0.6, escala=0.40)
img.alpha_composite(m, (1620, 1080 - m.height + 30))
img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=90)
