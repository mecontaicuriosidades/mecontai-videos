"""Rã-de-vidro, Parte 2 (BICHOS INSANOS #16). Formato v3 + ESTRATÉGIA DA SEMANA 30/11 (15–20 s).
Fatos (Taboada et al., Science 2022; Duke Pratt School; NIH NIBIB; Live Science; NPR): dormindo, a rã-de-vidro
(Hyalinobatrachium fleischmanni) tira o sangue de circulação e guarda cerca de 89% das células vermelhas no fígado,
que tem uma capa espelhada; assim fica de 2 a 3 vezes mais transparente; quando acorda e se mexe, o sangue volta;
o sangue amontoado não forma coágulo, e os cientistas estudam isso pensando em remédios anticoágulo.
Importa desenhos de video_ra_vidro_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, contador, O
import idioma
from video_ra_vidro_p1 import ra_barriga, ra_costas, folha, selo, SERIE, MATA1, MATA2, SANGUE

NOITE1 = (40, 50, 100); NOITE2 = (8, 10, 30)


def etiqueta(d, parte="P2"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def g_sumiu(d, img, t, T, label=True):
    etiqueta(d)
    # pisca entre "com sangue" e "sem sangue" no gancho
    sem = (t > 1.0) if label else True
    ra_barriga(d, 540, 950, 1.3, T, sangue=0.0 if sem else 1.0)
    if label:
        k = pop(min(1, max(0, t - 1.0) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1220, "CADÊ O SANGUE?", int(54 * k) + 1, AMARELO)


def c_recap(d, img, t, T):
    selo(d)
    folha(d, 540, 820, 1.0)
    ra_costas(d, 600, 830, 0.9, T, alfa=0.5)
    # zzz
    for i in range(3):
        y = 640 - i * 45 - (T * 30 % 40)
        rotulo(d, 760 + i * 35, y, "z", 40 + i * 10, (255, 255, 255), traduzir=False)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1060, "DORMINDO", int(52 * k) + 1, AMARELO)
        rotulo(d, 540, 1140, "A RÃ DA BARRIGA DE VIDRO", int(40 * k) + 1, (255, 255, 255))


def c_figado(d, img, t, T):
    # fígado espelhado enchendo de glóbulos vermelhos
    fx, fy = 540, 820
    d.ellipse([fx - 260, fy - 150, fx + 260, fy + 150], fill=(160, 60, 70), outline=O, width=7)
    d.arc([fx - 230, fy - 125, fx + 230, fy + 125], 200, 330, fill=(240, 240, 255), width=10)  # brilho de espelho
    n = int(10 + 40 * ease(t / 2.5))
    for i in range(n):
        a = i * 2.39996; r = 20 + (i * 37 % 190)
        x = fx + math.cos(a) * r * 1.0; y = fy + math.sin(a) * r * 0.55
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=SANGUE, outline=O, width=2)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 600, "FÍGADO ESPELHADO", int(46 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1040, "QUASE 90% DO SANGUE", int(48 * k) + 1, AMARELO)
        rotulo(d, 540, 1120, "SEM COÁGULO!", int(48 * k) + 1, (150, 255, 170))
        rotulo(d, 540, 1210, "ATÉ 3x MAIS TRANSPARENTE", int(50 * k) + 1, CIANO)


def c_cta(d, img, t, T):
    g_sumiu(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="SUMIU!", titulo_y=400, desenho=g_sumiu, fundo=(NOITE1, NOITE2),
         fala="Essa rã esconde quase todo o sangue pra ficar invisível!"),
    dict(tipo="fato", titulo="RÃ-DE-VIDRO", desenho=c_recap, fundo=(MATA1, MATA2),
         fala="É a rã-de-vidro, da barriga transparente. O truque é na hora de dormir."),
    dict(tipo="fato", titulo="NO FÍGADO", desenho=c_figado, fundo=((90, 40, 60), (25, 10, 18)),
         fala="Ela guarda quase noventa por cento das células vermelhas no fígado, e nada coagula. Mágica de sangue!"),
    dict(tipo="cta", titulo="SUMIU!", titulo_y=400, subtitulo="Parte 1 no perfil", subtitulo_y=520,
         desenho=c_cta, fundo=(NOITE1, NOITE2),
         fala="Segue pra ver o próximo Bichos Insanos amanhã! Porque essa rã..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "ra_vidro_p2.mp4"))
