"""Faz o teste: câmera de selfie, tapa um OLHO com a mão, conta até 5 e destampa — a PUPILA encolhe na hora
(CIÊNCIA BIZARRA #88). Teste de OLHOS, sozinho (só o celular ou um espelho), contagem 3-2-1, sem risco (não olhar pro sol).
Fatos: reflexo pupilar à luz — no escuro a pupila abre e, quando a luz volta, ela fecha em menos de 1 segundo; e o
reflexo é CONSENSUAL: luz em um olho faz as DUAS pupilas encolherem, porque o sinal vai pros dois lados do cérebro
(NCBI StatPearls "Physiology, Pupillary Reflex" NBK537180; Wikipedia "Pupillary light reflex" e "Consensual response")."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #88"
F1 = (30, 150, 160); F2 = (10, 50, 70)
PELE = (245, 200, 165); PELE2 = (210, 150, 115); CAB = (60, 40, 30); IRIS = (120, 80, 40); IRIS2 = (170, 120, 60)
CEL = (40, 45, 60); TELA = (200, 230, 255); LUZ = (255, 240, 150)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def olho(d, cx, cy, r, pupila=.4, w=7):
    """Olho de frente: branco, íris castanha e pupila preta (pupila = fração do raio da íris, 0.2 a 0.75)."""
    el(d, cx, cy, r * 1.5, r, (255, 255, 255), w)
    el(d, cx, cy, r * .78, r * .78, IRIS, max(3, w - 2))
    for i in range(12):
        a = i * math.pi / 6
        d.line([(cx + math.cos(a) * r * .3, cy + math.sin(a) * r * .3), (cx + math.cos(a) * r * .72, cy + math.sin(a) * r * .72)],
               fill=IRIS2, width=max(2, int(r * .04)))
    pr = r * .78 * pupila
    el(d, cx, cy, pr, pr, O, 0)
    el(d, cx - r * .25, cy - r * .25, r * .12, r * .12, (255, 255, 255), 0)


def rosto(d, cx, cy, s, T, tapa=1.0):
    """Rosto de frente; tapa (0..1) = mão cobrindo o olho direito da pessoa (lado esquerdo da tela)."""
    w = max(4, int(7 * s))
    d.ellipse([cx - 170 * s, cy - 200 * s, cx + 170 * s, cy + 190 * s], fill=PELE, outline=O, width=w)
    d.chord([cx - 185 * s, cy - 225 * s, cx + 185 * s, cy + 20 * s], 180, 360, fill=CAB, outline=O, width=w)
    olho(d, cx - 70 * s, cy, 28 * s, .35, max(3, w - 2))
    olho(d, cx + 70 * s, cy, 28 * s, .35, max(3, w - 2))
    d.arc([cx - 45 * s, cy + 70 * s, cx + 45 * s, cy + 120 * s], 20, 160, fill=O, width=w)
    if tapa > .02:
        y0 = cy + 330 * s - 330 * s * tapa
        d.rounded_rectangle([cx - 150 * s, y0 - 60 * s, cx + 5 * s, y0 + 60 * s], radius=int(50 * s), fill=PELE2, outline=O, width=w)
        d.rectangle([cx - 110 * s, y0 + 40 * s, cx - 30 * s, y0 + 260 * s], fill=PELE2, outline=O, width=w)
        for i in range(3):
            d.line([(cx - 140 * s + i * 45 * s, y0 - 40 * s), (cx - 140 * s + i * 45 * s, y0 + 20 * s)], fill=O, width=max(2, w - 3))


def celular(d, cx, cy, s):
    w = max(4, int(7 * s))
    d.rounded_rectangle([cx - 230 * s, cy - 400 * s, cx + 230 * s, cy + 400 * s], radius=int(50 * s), fill=CEL, outline=O, width=w)
    d.rounded_rectangle([cx - 200 * s, cy - 360 * s, cx + 200 * s, cy + 360 * s], radius=int(30 * s), fill=TELA, outline=O, width=max(3, w - 3))
    el(d, cx, cy - 382 * s, 9 * s, 9 * s, (20, 20, 30), 0)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    celular(d, 540, 900, .9)
    tapa = (.85 + .15 * math.sin(T * 3)) if label else 1.0
    rosto(d, 540, 900, .95, T, tapa=tapa)
    if label:
        k = pop(min(1, max(0, t - .4) / .5))
        if k > .05: rotulo(d, 540, 560, "CÂMERA DE SELFIE", int(46 * k) + 1, (255, 255, 255))
        k = pop(min(1, max(0, t - 1.2) / .5))
        if k > .05: rotulo(d, 540, 1250, "TAPA UM OLHO E DESTAMPA!", int(46 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    p = .75 - .5 * ease(min(1, max(0, u - .4) / .6))
    olho(d, 540, 880, 230, p, 9)
    k = pop(min(1, max(0, u - .3) / .4))
    if k > .05: rotulo(d, 540, 560, "DESTAMPOU!", int(60 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 1.4) / .4))
    if k > .05:
        seta(d, 860, 1170, 600, 940, AMARELO, 12)
        rotulo(d, 800, 1220, "A PUPILA FECHOU!", int(50 * k) + 1, AMARELO)


def c_dupla(d, img, t, T):
    selo(d)
    on = t > 1.4
    p = .35 if on else .7
    if t > 1.4: p = .7 - .38 * ease(min(1, (t - 1.4) / .6))
    olho(d, 300, 900, 120, p, 8)
    olho(d, 780, 900, 120, p, 8)
    # lanterna/luz entrando só no olho da esquerda
    if on:
        d.polygon([(130, 640), (230, 640), (330, 860), (260, 860)], fill=LUZ)
        brilhos(d, 180, 620, 60, T * 3, 8, AMARELO)
    k1 = pop(min(1, max(0, t - .2) / .4))
    if k1 > .05: rotulo(d, 540, 540, "LUZ SÓ NESTE OLHO...", int(52 * k1) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 2.4) / .4))
    if k2 > .05: rotulo(d, 540, 1100, "AS DUAS ENCOLHEM!", int(60 * k2) + 1, AMARELO)
    k3 = pop(min(1, max(0, t - 4.4) / .4))
    if k3 > .05: rotulo(d, 540, 1200, "REFLEXO EM DUPLA!", int(52 * k3) + 1, CIANO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ENCOLHEU!", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: abre a câmera de selfie, tapa um olho com a mão, e espera."),
    dict(tipo="fato", titulo="OLHA!", desenho=c_contagem, fundo=((255, 235, 210), (235, 150, 90)),
         fala="Três, dois, um... destampa e olha! A bolinha preta encolheu na hora! É a sua pupila fugindo da luz!"),
    dict(tipo="fato", titulo="EM DUPLA", desenho=c_dupla, fundo=((60, 30, 110), (20, 10, 45)),
         fala="E o mais louco: luz num olho só, e as duas pupilas encolhem juntas, até a do olho que nem levou luz! Reflexo em dupla!"),
    dict(tipo="cta", titulo="ENCOLHEU!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não viu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "pupila.mp4"))
