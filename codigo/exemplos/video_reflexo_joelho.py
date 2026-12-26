"""Sua perna CHUTA sozinha, sem o cérebro mandar (reflexo patelar) (CIÊNCIA BIZARRA #74). Gancho "IMPOSSÍVEL"
(o cérebro não comanda esse chute), sozinho e sem objeto: sentado, cruza as pernas e bate DE LEVE com a lateral da mão logo
abaixo do joelho; contagem 3-2-1.
Fatos: é o reflexo patelar (reflexo miotático): a batida estica o músculo da coxa, o sinal vai até a medula espinhal e volta
direto pro músculo, com uma única sinapse; acontece todo dentro da medula, sem precisar do cérebro (Michigan State
University, Introduction to Neuroscience, "Spinal Reflexes"; Wikipedia "Patellar reflex"). Médicos testam esse reflexo
com um martelinho. Seguro: batida de leve, sem objeto."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #74"
F1 = (255, 150, 120); F2 = (180, 50, 60)
PELE = (235, 180, 140); PELE2 = (205, 145, 105); CALCA = (60, 90, 170); CALCA2 = (40, 65, 130)
CADEIRA = (150, 95, 60); TENIS = (240, 240, 245)
NERVO = (255, 230, 80); MEDULA = (250, 200, 210); OSSO = (245, 240, 225)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def perna(d, jx, jy, s, chute=0.0, mao=0.0):
    """Perna cruzada vista de lado: coxa vinda da esquerda até o joelho (jx, jy); canela pendurada.
    chute (0..1) levanta a canela. mao (0..1) = mão batendo logo abaixo do joelho. Retorna o ponto da batida."""
    # cadeira e a outra perna embaixo
    d.rectangle([jx - 470 * s, jy + 40 * s, jx - 120 * s, jy + 85 * s], fill=CADEIRA, outline=O, width=7)
    d.rectangle([jx - 450 * s, jy + 85 * s, jx - 420 * s, jy + 400 * s], fill=CADEIRA, outline=O, width=6)
    d.rectangle([jx - 170 * s, jy + 85 * s, jx - 140 * s, jy + 400 * s], fill=CADEIRA, outline=O, width=6)
    membro(d, [(jx - 380 * s, jy + 20 * s), (jx - 60 * s, jy + 30 * s), (jx - 50 * s, jy + 360 * s)], 78 * s, CALCA2)
    # coxa de cima
    membro(d, [(jx - 400 * s, jy - 30 * s), (jx, jy)], 90 * s, CALCA)
    a = math.radians(90 - 70 * chute)  # 90 = pendurada; menor = chute pra frente
    kx, ky = jx + math.cos(a) * 300 * s, jy + math.sin(a) * 300 * s
    membro(d, [(jx, jy), (kx, ky)], 70 * s, CALCA)
    # tênis
    fx, fy = kx + math.cos(a - math.pi / 2) * -10 * s, ky
    d.rounded_rectangle([fx - 30 * s, fy - 25 * s, fx + 110 * s, fy + 35 * s], radius=int(25 * s), fill=TENIS, outline=O, width=7)
    el(d, jx, jy, 52 * s, 52 * s, CALCA, 7)  # joelho
    px, py = jx + math.cos(a) * 85 * s, jy + math.sin(a) * 85 * s  # logo abaixo da patela
    if mao > 0:
        hx = px + (60 + 80 * (1 - mao)) * s
        d.rounded_rectangle([hx, py - 35 * s, hx + 180 * s, py + 35 * s], radius=int(32 * s), fill=PELE, outline=O, width=7)
        d.line([(hx + 40 * s, py - 30 * s), (hx + 40 * s, py + 30 * s)], fill=PELE2, width=4)
    return px, py


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    u = (T * .8) % 1
    mao = 1.0 if u < .15 else max(0, 1 - (u - .15) * 3)
    ch = max(0, math.sin(min(1, max(0, (u - .12) / .45)) * math.pi))
    px, py = perna(d, 560, 760, 1.0, chute=ch, mao=mao)
    if u < .2:
        brilhos(d, px, py, 50, T, n=6)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1250, "BATE DE LEVE AQUI!", int(58 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    ch = max(0, math.sin(min(1, u / .5) * math.pi)) if u < .5 else .25 * max(0, math.sin((u - .5) * 6)) * max(0, 1 - (u - .5))
    perna(d, 520, 760, 1.0, chute=ch, mao=0)
    k = pop(min(1, u / .4))
    if k > .05: rotulo(d, 540, 560, "CHUTOU SOZINHA!", int(60 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 1.3) / .4))
    if k > .05: rotulo(d, 540, 1235, "REFLEXO PATELAR", int(58 * k) + 1, AMARELO)


def c_atalho(d, img, t, T):
    selo(d)
    # silhueta: cérebro em cima, medula descendo, coxa com o caminho do sinal
    el(d, 250, 640, 120, 85, (255, 170, 185), 7)
    for k in range(3):
        d.arc([170 + k * 50, 590, 250 + k * 50, 690], 200, 340, fill=(220, 120, 140), width=5)
    d.rounded_rectangle([225, 710, 275, 1120], radius=25, fill=MEDULA, outline=O, width=6)
    # perna simplificada
    membro(d, [(300, 1100), (760, 1100)], 90, CALCA)
    membro(d, [(760, 1100), (800, 1270)], 70, CALCA)
    el(d, 760, 1100, 48, 48, CALCA, 7)
    # sinal: vai do joelho até a medula e volta pra coxa
    u = ease(min(1, max(0, t - .3) / 1.6))
    path = [(740, 1080), (520, 980), (275, 960), (520, 1040), (600, 1100)]
    segs = len(path) - 1
    pos = u * segs
    for i in range(min(segs, int(pos) + 1)):
        a, b = path[i], path[i + 1]
        f = min(1, pos - i)
        d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=NERVO, width=12)
    i = min(segs - 1, int(pos)); f = min(1, pos - i)
    a, b = path[i], path[i + 1]
    x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
    el(d, x, y, 18 + 4 * math.sin(T * 10), 18 + 4 * math.sin(T * 10), NERVO, 5)
    k = pop(min(1, max(0, t - .6) / .4))
    if k > .05: rotulo(d, 520, 900, "MEDULA", int(50 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 2.0) / .4))
    if k > .05:
        d.line([(160, 560), (340, 720)], fill=O, width=24); d.line([(160, 560), (340, 720)], fill=(230, 50, 50), width=12)
        rotulo(d, 640, 640, "O CÉREBRO NEM", int(50 * k) + 1, (255, 255, 255))
        rotulo(d, 640, 710, "PARTICIPA!", int(50 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 3.4) / .4))
    if k > .05: rotulo(d, 540, 1238, "ATALHO DE FÁBRICA!", int(56 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="CHUTA?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Sua perna chuta sozinha! Senta, cruza as pernas e bate de leve logo abaixo do joelho!"),
    dict(tipo="fato", titulo="CHUTOU?", desenho=c_contagem, fundo=((150, 220, 190), (30, 120, 90)),
         fala="Três, dois, um... chutou sozinha? É o reflexo patelar, o do martelinho do médico!"),
    dict(tipo="fato", titulo="O ATALHO", desenho=c_atalho, fundo=((170, 200, 255), (50, 70, 170)),
         fala="O sinal vai até a medula e volta direto pro músculo. O cérebro nem participa. Atalho de fábrica!"),
    dict(tipo="cta", titulo="CHUTA?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não chutou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "reflexo_joelho.mp4"))
