"""Camaleão, Parte 2 (BICHOS INSANOS #20). Formato v3 + ESTRATÉGIA DA SEMANA 30/11 (15–20 s).
Fatos (Teyssier, Saenko, van der Marel & Milinkovitch, Nature Communications 6:6368, 2015; Universidade de
Genebra, comunicado 10/03/2015): o camaleão-pantera muda de cor ajustando uma rede de nanocristais de guanina
nos iridóforos da pele (cor estrutural, por interferência da luz): relaxado, os cristais ficam juntos e
refletem azul (com o pigmento amarelo, a pele fica verde); excitado, a rede se afasta e aparecem amarelos,
laranjas e vermelhos. Os machos fazem a troca em 1 a 2 minutos para cortejar uma fêmea ou enfrentar um rival.
Importa desenhos de video_camaleao_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma
from video_camaleao_p1 import camaleao, galho, selo, SERIE

NOITE1 = (70, 40, 110); NOITE2 = (16, 8, 30)
CALMO = ((80, 190, 110), (40, 130, 80))
AGITADO = ((255, 150, 40), (220, 60, 50))


def etiqueta(d, parte="P2"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def mistura(a, b, f):
    return tuple(int(a[i] + (b[i] - a[i]) * f) for i in range(3))


def cores(f):
    return mistura(CALMO[0], AGITADO[0], f), mistura(CALMO[1], AGITADO[1], f)


def onda(T, vel=0.5):
    return 0.5 - 0.5 * math.cos(T * vel * 2 * math.pi)


def g_cores(d, img, t, T, label=True):
    etiqueta(d)
    galho(d, 160, 980, 1060)
    f = onda(T)
    c1, c2 = cores(f)
    camaleao(d, 560, 1060, 1.2, T, cor=c1, cor2=c2)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1180, "CRISTAIS NA PELE!", int(58 * k) + 1, AMARELO)


def c_cristais(d, img, t, T):
    selo(d)
    f = onda(T, 0.45)
    # quadro da pele com a rede de cristais: juntos (azul) x afastados (amarelo/vermelho)
    x0, y0, w, h = 140, 560, 800, 520
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=30, fill=(30, 30, 50), outline=O, width=6)
    passo = 46 + f * 34
    cor = mistura((70, 150, 255), (255, 130, 40), f)
    cx, cy = x0 + w / 2, y0 + h / 2
    n = 6
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x = cx + i * passo
            y = cy + j * passo * 0.87 + (passo / 2 if i % 2 else 0) * 0.87
            if x0 + 25 < x < x0 + w - 25 and y0 + 25 < y < y0 + h - 25:
                d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=cor, outline=O, width=2)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        if f < 0.5:
            rotulo(d, 540, 1150, "CALMO: JUNTINHOS", int(52 * k) + 1, (140, 200, 255))
        else:
            rotulo(d, 540, 1150, "AGITADO: SE AFASTAM", int(52 * k) + 1, (255, 170, 80))
        rotulo(d, 540, 1225, "O CAMALEÃO DA LÍNGUA-ESTILINGUE", int(36 * k) + 1, (255, 255, 255))


def c_rival(d, img, t, T):
    galho(d, 40, 1040, 1020)
    f = ease(min(1, max(0, t - 0.5) / 1.2))
    c1, c2 = cores(f)
    camaleao(d, 260, 1020, 0.8, T, cor=c1, cor2=c2, lado=1)
    c1b, c2b = cores(f * 0.8)
    camaleao(d, 820, 1020, 0.8, T + 1.3, cor=c1b, cor2=c2b, lado=-1)
    if f > 0.8:
        brilhos(d, 540, 760, 90, T, n=8)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 620, "EM 1 A 2 MINUTOS", int(54 * k) + 1, AMARELO)
        rotulo(d, 540, 1150, "PAQUERA OU BRIGA", int(54 * k) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_cores(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="CRISTAIS!", titulo_y=400, desenho=g_cores, fundo=(NOITE1, NOITE2),
         fala="Esse bicho muda de cor mexendo em cristais dentro da pele!"),
    dict(tipo="fato", titulo="CAMALEÃO", desenho=c_cristais, fundo=((40, 60, 110), (8, 12, 28)),
         fala="É o da língua-estilingue. Calmo, os cristais ficam juntinhos; agitado, se afastam."),
    dict(tipo="fato", titulo="A VIRADA", desenho=c_rival, fundo=((120, 60, 40), (30, 14, 8)),
         fala="O macho troca de cor em um ou dois minutos pra paquerar ou brigar. Roupa de festa!"),
    dict(tipo="cta", titulo="CRISTAIS!", titulo_y=400, subtitulo="Parte 1 no perfil", subtitulo_y=520,
         desenho=c_cta, fundo=(NOITE1, NOITE2),
         fala="Segue pra ver o próximo Bichos Insanos amanhã! Porque esse bicho..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "camaleao_p2.mp4"))
