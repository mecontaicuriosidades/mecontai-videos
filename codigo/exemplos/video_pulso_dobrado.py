"""Faz o teste: dobra o pulso pra baixo e tenta fechar a mão com força — a força some (CIÊNCIA BIZARRA #46).
Teste de MÃO, contagem 3-2-1, sem risco (sem forçar).
Fatos: a força da mão depende da posição do pulso — fora da posição natural (levemente pra trás, ~35°) ela cai pra cerca
de 2/3 a 3/4, e com o pulso dobrado pra frente é das mais fracas (O'Driscoll et al., Journal of Hand Surgery 1992, Mayo
Clinic; Li, University of Pittsburgh 2002, revisão com Hazelton et al.). Os músculos que mais fecham os dedos ficam no
antebraço e puxam os dedos por tendões que passam pelo pulso. Curiosidade, sem conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #46"
V1 = (80, 200, 140); V2 = (8, 66, 70)
PELE = (196, 134, 94); PELE2 = (160, 100, 66); MANGA = (250, 205, 70); VERM = (240, 80, 70); VERDE = (110, 230, 140)
FIO = (255, 240, 160)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def mao(d, x0, wx, wy, s, ang, fecha, raiox=False, T=0, frouxo=False):
    """Braço de perfil vindo da esquerda (x0) até o pulso (wx, wy), palma pra baixo. ang = quanto o pulso dobra pra
    baixo; fecha 0..1 = dedos fechados. raiox mostra o músculo e o tendão."""
    def anda(p, a, l): return (p[0] + math.cos(math.radians(a)) * l * s, p[1] + math.sin(math.radians(a)) * l * s)
    membro(d, [(x0, wy), (wx, wy)], 118 * s, PELE)
    no = anda((wx, wy), ang, 135)  # nós dos dedos
    perp = ang - 90
    dedos = []
    for i in range(3, -1, -1):  # do fundo pra frente
        b = anda(no, perp, 26 - i * 17); b = anda(b, ang, (i % 3) * 4)
        a = ang; pts = [b]
        for l, g in ((78, 86), (56, 98), (42, 62)):
            a += g * fecha + 6; pts.append(anda(pts[-1], a, l))
        dedos.append(pts); membro(d, pts, 40 * s, PELE2 if i == 3 else PELE)
    membro(d, [(wx, wy), no], 112 * s, PELE)
    # polegar
    b = anda(anda((wx, wy), ang, 60), ang + 90, 30)
    membro(d, [b, anda(b, ang + 42 - 30 * fecha, 70), anda(anda(b, ang + 42 - 30 * fecha, 70), ang + 62 - 60 * (1 - fecha) - 30 * fecha, 52)], 42 * s, PELE)
    # tampa a emenda do pulso
    q = 52 * s; d.ellipse([wx - q, wy - q, wx + q, wy + q], fill=PELE)
    d.polygon([(wx - 80 * s, wy - 55 * s), (wx, wy - 55 * s), (wx, wy + 55 * s), (wx - 80 * s, wy + 55 * s)], fill=PELE)
    if x0 < 60 and not raiox:
        d.rectangle([x0 - 80, wy - 82 * s, x0 + 150 * s, wy + 82 * s], fill=MANGA, outline=O, width=8)
    if raiox:
        mx = (x0 + wx) / 2 - 30; k = 1 if frouxo else 1 + .08 * math.sin(T * 9)
        d.ellipse([mx - 190 * s, wy - 44 * s * k, mx + 150 * s, wy + 44 * s * k], fill=(225, 70, 80), outline=O, width=7)
        for j in (-1, 0, 1):
            d.arc([mx - 180 * s, wy - 60 * s + j * 18, mx + 140 * s, wy + 60 * s + j * 18], 200 if j < 1 else 20, 340 if j < 1 else 160, fill=(255, 150, 150), width=5)
        pf = dedos[-1]
        cam = [(mx + 145 * s, wy), (wx - 60 * s, wy + 8), anda((wx, wy), ang + 70, 36), anda(no, ang + 90, 26)] + pf[1:3]
        if frouxo:  # fio ondulado no trecho do braço
            a, b = cam[0], cam[1]
            on = [(a[0] + (b[0] - a[0]) * u / 14, a[1] + math.sin(u * 1.5 + T * 5) * 20) for u in range(15)]
            cam = on + cam[2:]
        d.line(cam, fill=O, width=20, joint="curve"); d.line(cam, fill=FIO, width=10, joint="curve")
    return no


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    f = .30 + .06 * math.sin(T * 9)
    tr = 4 * math.sin(T * 24)
    mao(d, -30, 560, 800 + tr, 1.35, 88, f)
    d.arc([560 - 10, 660, 840, 940], -80, 5, fill=AMARELO, width=16)  # seta curva: dobra
    a = math.radians(5); x, y = 415 + 285 + 0, 815
    d.polygon([(805, 800), (868, 800), (838, 852)], fill=AMARELO)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05:
            rotulo(d, 815, 625, "DOBRA O PULSO", int(50 * k) + 1, (255, 255, 255))
            rotulo(d, 640, 1235, "E APERTA A MÃO!", int(58 * k) + 1, AMARELO)


def barra(d, x, y, v, cor):
    for i in range(6):
        c = cor if i < v else (70, 60, 100)
        d.rounded_rectangle([x + i * 46, y - 30, x + i * 46 + 36, y + 30], radius=8, fill=c, outline=O, width=5)


def c_forca(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        mao(d, -30, 400, 780, 1.1, 88, .25)
        rotulo(d, 800, 860, str(max(1, n)), int(300 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    for yy, c in ((500, (110, 40, 70)), (872, (24, 96, 84))):
        if yy > 600 and t < 2.6: continue
        d.rounded_rectangle([40, yy, 1040, yy + 350], radius=40, fill=c, outline=O, width=8)
    mao(d, 125, 360, 610, .82, 88, .28 + .05 * math.sin(T * 9))
    k = pop(min(1, (t - 1.5) / .4))
    rotulo(d, 780, 590, "PULSO DOBRADO", int(48 * k) + 1, (255, 255, 255)); barra(d, 645, 690, 2 if math.sin(T * 9) > -.5 else 1, VERM)
    if t > 2.6:
        k = pop(min(1, (t - 2.6) / .4))
        mao(d, 125, 340, 1010, .92, -12, .25 + .75 * ease(min(1, (t - 2.6) / .5)))
        rotulo(d, 780, 975, "PULSO RETO", int(48 * k) + 1, (255, 255, 255)); barra(d, 645, 1075, int(6 * min(1, (t - 2.6) / .7)), VERDE)


def c_fio(d, img, t, T):
    selo(d)
    u = .5 - .5 * math.cos(T * 2.4)
    mao(d, -30, 640, 800, 1.35, 86 * u, 1 - .72 * u, raiox=True, T=T, frouxo=u > .55)
    k = pop(min(1, max(0, t - .4) / .4))
    if k > .05:
        rotulo(d, 330, 640, "O MÚSCULO MORA AQUI", int(44 * k) + 1, (255, 170, 170))
    k = pop(min(1, max(0, t - 3.9) / .4))
    if k > .05:
        rotulo(d, 290, 985, "CORDINHA:", int(46 * k) + 1, FIO)
        rotulo(d, 290, 1045, "O TENDÃO", int(46 * k) + 1, FIO)
        seta(d, 330, 940, 420, 845, FIO, 10)
    k = pop(min(1, max(0, t - 5.4) / .4))
    if k > .05: rotulo(d, 540, 1235, "MÃO DE MARIONETE!", int(56 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="SEM FORÇA!", titulo_y=400, desenho=g_teste, fundo=(V1, V2),
         fala="Dobra o pulso pra baixo e tenta fechar a mão com força!"),
    dict(tipo="fato", titulo="SUMIU?", desenho=c_forca, fundo=((250, 160, 120), (120, 36, 60)),
         fala="Três, dois, um... cadê a força? Deixa o pulso reto, e ela volta na hora!"),
    dict(tipo="fato", titulo="O MOTIVO", desenho=c_fio, fundo=((90, 120, 220), (20, 20, 80)),
         fala="O músculo dos dedos mora no antebraço. Dobrou o pulso, a cordinha afrouxa! Mão de marionete!"),
    dict(tipo="cta", titulo="SEM FORÇA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(V1, V2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Duvida? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "pulso_dobrado.mp4"))
