"""Faz o teste: desenha uma letra E na testa com o dedo — pra você ler ou pros outros lerem? (CIÊNCIA BIZARRA #51).
Teste de TESTA/dedo, contagem 3-2-1, sem risco.
Fatos: R. Glen Hass, "Perspective taking and self-awareness: Drawing an E on your forehead", Journal of Personality and
Social Psychology, 1984 (175 universitárias, 3 experimentos): com uma câmera de vídeo ao lado, mais gente desenhou o E do
jeito que quem está de fora lê. O vídeo NÃO diz que isso revela a personalidade de ninguém.
ATENÇÃO (tradução): visto de frente, o E normal = os outros leem; o E espelhado = só você lê. As letras são traços."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #51"
Y1 = (190, 120, 235); Y2 = (62, 18, 104)
PELE = (252, 214, 180); PELE2 = (228, 172, 138); CAB = (214, 96, 40); BLUSA = (250, 200, 60); TINTA = (235, 50, 90)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def letra(d, cx, cy, h, prog=1.0, espelho=False, cor=TINTA):
    """E em traços. espelho=True -> aberto pra esquerda da tela. Retorna a ponta do traço (onde está o dedo)."""
    m = -1 if espelho else 1; w = h * .36
    tr = [[(w, -.5 * h), (-w, -.5 * h), (-w, .5 * h), (w, .5 * h)], [(-w, 0), (w * .7, 0)]]
    tr = [[(cx + m * x, cy + y) for x, y in p] for p in tr]
    tot = sum(math.dist(a, b) for p in tr for a, b in zip(p, p[1:])); falta = tot * max(0, min(1, prog)); ponta = tr[0][0]; des = []
    for p in tr:
        cam = [p[0]]
        for a, b in zip(p, p[1:]):
            l = math.dist(a, b)
            if falta <= 0: break
            u = min(1, falta / l); cam.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)); falta -= l; ponta = cam[-1]
        if len(cam) > 1: des.append(cam)
    L = h * .2
    for e, c in ((h * .09, (255, 255, 255)), (0, cor)):
        for cam in des:
            d.line(cam, fill=c, width=int(L + e), joint="curve")
            for x, y in cam: r = (L + e) / 2; d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    return ponta


def rosto(d, cx, cy, s, T, boca="riso", olha=(0, 0), corpo=True, cab=CAB, pele=PELE, blusa=BLUSA):
    """De frente, testa grande. (cx, cy) = meio do rosto."""
    w = max(5, int(9 * s))
    if corpo:
        d.rounded_rectangle([cx - 190 * s, cy + 235 * s, cx + 190 * s, cy + 430 * s], radius=int(80 * s), fill=blusa, outline=O, width=w)
        membro(d, [(cx, cy + 160 * s), (cx, cy + 250 * s)], 84 * s, pele)
    for sx in (-1, 1):  # maria-chiquinha
        d.ellipse([cx + (sx * 214 - 62) * s, cy - 96 * s, cx + (sx * 214 + 62) * s, cy + 66 * s], fill=cab, outline=O, width=w)
    d.ellipse([cx - 188 * s, cy - 232 * s, cx + 188 * s, cy + 130 * s], fill=cab, outline=O, width=w)
    for sx in (-1, 1): d.ellipse([cx + (sx * 168 - 32) * s, cy - 6 * s, cx + (sx * 168 + 32) * s, cy + 72 * s], fill=pele, outline=O, width=w)
    d.ellipse([cx - 166 * s, cy - 190 * s, cx + 166 * s, cy + 200 * s], fill=pele, outline=O, width=w)
    for sx in (-1, 1):
        ex, ey = cx + sx * 66 * s, cy + 46 * s; r = 32 * s
        if T % 3.3 < .12: d.line([(ex - r, ey), (ex + r, ey)], fill=O, width=w)
        else:
            d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(255, 255, 255), outline=O, width=max(4, w - 3))
            q = 14 * s; px, py = ex + olha[0] * 13 * s, ey + olha[1] * 13 * s; d.ellipse([px - q, py - q, px + q, py + q], fill=O)
        d.ellipse([cx + (sx * 112 - 24) * s, cy + 84 * s, cx + (sx * 112 + 24) * s, cy + 112 * s], fill=(255, 170, 160))
    d.arc([cx - 14 * s, cy + 66 * s, cx + 14 * s, cy + 92 * s], 20, 160, fill=PELE2, width=max(4, w - 2))
    if boca == "riso": d.chord([cx - 46 * s, cy + 92 * s, cx + 46 * s, cy + 164 * s], 0, 180, fill=(140, 36, 54), outline=O, width=w)
    else: d.ellipse([cx - 22 * s, cy + 108 * s, cx + 22 * s, cy + 156 * s], fill=(140, 36, 54), outline=O, width=w)


def dedo(d, x, y, s):
    """Mão com o indicador apontando pro ponto (x, y), vinda da direita de baixo."""
    b = (x + 108 * s, y + 92 * s)
    membro(d, [(b[0] + 30 * s, b[1] + 30 * s), (b[0] + 200 * s, b[1] + 330 * s)], 84 * s, PELE)
    membro(d, [(x + 22 * s, y + 20 * s), b], 44 * s, PELE)
    d.ellipse([b[0] - 46 * s, b[1] - 40 * s, b[0] + 92 * s, b[1] + 98 * s], fill=PELE, outline=O, width=8)
    for k in range(3):
        xx, yy = b[0] - 22 * s + k * 12 * s, b[1] + (22 + k * 31) * s
        d.rounded_rectangle([xx - 30 * s, yy - 17 * s, xx + 48 * s, yy + 17 * s], radius=int(16 * s), fill=PELE, outline=O, width=6)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    rosto(d, 530, 840, 1.15, T, boca="o", olha=(.3, -1))
    p = letra(d, 530, 745, 150, prog=min(1, .25 + t / 1.1))
    j = 5 * math.sin(T * 8)
    dedo(d, p[0] + 8, p[1] + 8 + (j if t > .9 else 0), 1.0)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 650, 1240, "SEM PENSAR!", int(60 * k) + 1, AMARELO)


def c_qual(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    for i, (x, c) in enumerate(((285, (40, 120, 150)), (795, (200, 90, 60)))):
        t0 = 1.5 + i * 1.1
        if t < t0: continue
        k = pop(min(1, (t - t0) / .4))
        d.rounded_rectangle([x - 235, 560, x + 235, 1170], radius=40, fill=c, outline=O, width=8)
        rosto(d, x, 905, .8, T + i, corpo=False, olha=(0, -1) if i == 0 else (0, 0), cab=(CAB, (50, 40, 70))[i], pele=(PELE, (176, 118, 80))[i])
        letra(d, x, 838, 98, espelho=i == 0)
        rotulo(d, x, 620, ("SÓ VOCÊ LÊ", "OS OUTROS LEEM")[i], int(44 * k) + 1)
    k = pop(min(1, max(0, t - 3.2) / .4))
    if k > .05: rotulo(d, 540, 1235, "QUAL FOI O SEU?", int(60 * k) + 1, AMARELO)


def camera(d, cx, cy, s, T):
    for x in (-95, 0, 95): d.line([(cx, cy + 60 * s), (cx + x * s, cy + 330 * s)], fill=O, width=int(26 * s)); d.line([(cx, cy + 60 * s), (cx + x * s, cy + 330 * s)], fill=(150, 150, 170), width=int(12 * s))
    for x in (-38, 70):
        d.ellipse([cx + (x - 52) * s, cy - 168 * s, cx + (x + 52) * s, cy - 64 * s], fill=(70, 74, 100), outline=O, width=8)
        a = T * 3
        for k in range(3): d.line([(cx + x * s, cy - 116 * s), (cx + x * s + math.cos(a + k * 2.09) * 38 * s, cy - 116 * s + math.sin(a + k * 2.09) * 38 * s)], fill=(170, 176, 210), width=7)
    d.polygon([(cx - 100 * s, cy - 30 * s), (cx - 172 * s, cy - 62 * s), (cx - 172 * s, cy + 62 * s), (cx - 100 * s, cy + 30 * s)], fill=(50, 52, 74)); d.line([(cx - 100 * s, cy - 30 * s), (cx - 172 * s, cy - 62 * s), (cx - 172 * s, cy + 62 * s), (cx - 100 * s, cy + 30 * s)], fill=O, width=8, joint="curve")
    d.rounded_rectangle([cx - 110 * s, cy - 72 * s, cx + 120 * s, cy + 74 * s], radius=20, fill=(96, 102, 136), outline=O, width=9)
    if T % .9 < .55: d.ellipse([cx + 62 * s, cy - 48 * s, cx + 98 * s, cy - 12 * s], fill=(255, 60, 60), outline=O, width=4)


def c_camera(d, img, t, T):
    selo(d)
    d.rectangle([0, 1180, 1080, 1920], fill=(150, 84, 70)); d.line([(0, 1180), (1080, 1180)], fill=O, width=8)
    rosto(d, 330, 850, 1.0, T, olha=(1, 0), cab=(50, 40, 70), pele=(240, 196, 156), blusa=(90, 170, 240))
    letra(d, 330, 768, 125, prog=min(1, max(0, t - .6) / 1.0))
    camera(d, 830, 850, 1.0, T)
    rotulo(d, 830, 610, "1984", int(90 * pop(min(1, t / .4))) + 1, AMARELO, traduzir=False)
    k = pop(min(1, max(0, t - 2.4) / .4))
    if k > .05 and t < 5.0: rotulo(d, 540, 1235, "MAIS GENTE VIROU PROS OUTROS", int(46 * k) + 1)
    k = pop(min(1, max(0, t - 5.0) / .4))
    if k > .05: rotulo(d, 540, 1235, "CÉREBRO EXIBIDO!", int(60 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t + 2, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="NA TESTA!", titulo_y=400, desenho=g_teste, fundo=(Y1, Y2),
         fala="Desenha a letra E na sua testa com o dedo! Agora! Sem pensar!"),
    dict(tipo="fato", titulo="PRA QUEM?", desenho=c_qual, fundo=((80, 180, 120), (10, 60, 70)),
         fala="Três, dois, um... ficou certo pra você ler, ou pra quem te olha?"),
    dict(tipo="fato", titulo="A CÂMERA", desenho=c_camera, fundo=((250, 170, 80), (150, 50, 60)),
         fala="Num estudo, com uma câmera do lado, mais gente fez virado pros outros! Cérebro exibido!"),
    dict(tipo="cta", titulo="NA TESTA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(Y1, Y2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Pensou demais? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "letra_testa.mp4"))
