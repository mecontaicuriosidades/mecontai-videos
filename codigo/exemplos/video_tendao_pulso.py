"""Faz o teste: junta o polegar com o mindinho e dobra o pulso — aparece (ou não) um tendão no meio do pulso
(CIÊNCIA BIZARRA #31). Formato v3 + ESTRATÉGIA DA SEMANA 07/12: avulso "FAZ O TESTE" (fato que a pessoa testa agora,
sentada, em 5 s, sem risco), instrução no 1º segundo, 15–20 s, opinião da MAIA, final em loop.
Fatos (NCBI StatPearls "Anatomy, Shoulder and Upper Limb, Hand Palmaris Tendon" (NBK519516); revisões em PMC sobre a
prevalência da ausência do palmar longo, ex. PMC7708024; Wikipedia "Palmaris longus muscle"): o tendão que salta no
meio do pulso com o teste de Schaeffer (polegar encostado no mindinho + pulso dobrado) é do músculo palmar longo; ele
falta em cerca de 15% das pessoas (varia muito entre populações) — "mais ou menos 1 em cada 7"; a ausência quase não
muda a força da mão, e por isso o tendão é muito usado por cirurgiões como enxerto (peça de reposição).
Curiosidade de anatomia, sem conselho de saúde; o teste não força nada."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #31"
VA1 = (40, 150, 135); VA2 = (6, 40, 36)
PELE = (240, 195, 160); PELE2 = (205, 150, 115); TENDAO = (255, 245, 220)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def dedo(d, pts, larg, cor=PELE):
    d.line(pts, fill=O, width=int(larg + 12), joint="curve")
    for p in pts:
        d.ellipse([p[0] - larg / 2 - 6, p[1] - larg / 2 - 6, p[0] + larg / 2 + 6, p[1] + larg / 2 + 6], fill=O)
    d.line(pts, fill=cor, width=int(larg), joint="curve")
    for p in pts:
        d.ellipse([p[0] - larg / 2, p[1] - larg / 2, p[0] + larg / 2, p[1] + larg / 2], fill=cor)


def braco(d, cx, topo, s, T, tendao=1.0, junta=1.0, base=1300):
    """Antebraço com a palma virada pra gente; polegar e mindinho se encostando (junta 0..1).
    tendao: 0 = sem tendão (pulso liso), 1 = tendão saltado no meio do pulso."""
    pulso = topo + 330 * s
    # antebraço
    d.polygon([(cx - 120 * s, pulso), (cx + 120 * s, pulso), (cx + 160 * s, base), (cx - 160 * s, base)], fill=PELE, outline=O)
    d.line([(cx - 120 * s, pulso), (cx - 160 * s, base)], fill=O, width=8)
    d.line([(cx + 120 * s, pulso), (cx + 160 * s, base)], fill=O, width=8)
    # dobrinhas do pulso
    for k in range(2):
        d.arc([cx - 100 * s, pulso + (10 + k * 22) * s, cx + 100 * s, pulso + (50 + k * 22) * s], 200, 340, fill=PELE2, width=4)
    # tendão
    if tendao > 0.05:
        y0, y1 = pulso + 10 * s, pulso + 330 * s
        lg = 30 * s * tendao
        d.rounded_rectangle([cx - lg / 2 - 5, y0, cx + lg / 2 + 5, y1], radius=int(lg / 2 + 5), fill=PELE2)
        d.rounded_rectangle([cx - lg / 2, y0, cx + lg / 2, y1 - 6], radius=int(lg / 2), fill=TENDAO)
    # palma
    d.rounded_rectangle([cx - 160 * s, topo, cx + 160 * s, pulso + 30 * s], radius=int(80 * s), fill=PELE, outline=O, width=8)
    d.arc([cx - 90 * s, topo + 120 * s, cx + 70 * s, topo + 300 * s], 250, 330, fill=PELE2, width=5)
    # dedos do meio retos
    larg = 62 * s
    for x, c in ((-62, 230), (8, 250), (78, 225)):
        bx = cx + x * s
        dedo(d, [(bx, topo + 30 * s), (bx, topo - c * s)], larg)
    # ponto de encontro
    mx, my = cx + 10 * s, topo + 40 * s
    # mindinho (esquerda) dobra até o encontro
    p0 = (cx - 130 * s, topo + 40 * s)
    p_reto = (cx - 150 * s, topo - 170 * s)
    p_m = (p0[0] + (mx - 30 * s - p0[0]) * junta, p_reto[1] + (my - 20 * s - p_reto[1]) * junta)
    dedo(d, [p0, (p0[0] - 10 * s, topo - 60 * s * (1 - junta) - 20 * s), p_m], 54 * s)
    # polegar (direita) sai da base da palma e vai ao encontro
    q0 = (cx + 150 * s, topo + 230 * s)
    q_reto = (cx + 290 * s, topo + 60 * s)
    q_m = (q_reto[0] + (mx + 30 * s - q_reto[0]) * junta, q_reto[1] + (my + 10 * s - q_reto[1]) * junta)
    dedo(d, [q0, (cx + 200 * s, topo + 120 * s), q_m], 70 * s)
    if junta > 0.95:
        brilhos(d, mx, my - 10 * s, 50 * s, T, n=5)
    return cx, pulso


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    j = ease(min(1, max(0, t - 0.2) / 0.8)) if label else 1.0
    tdn = ease(min(1, max(0, t - 1.0) / 0.8)) if label else 1.0
    cx, pulso = braco(d, 540, 770, 0.8, T, tendao=tdn, junta=j, base=1300)
    seta(d, 880, pulso + 110, 580, pulso + 110, cor=AMARELO, w=12)
    rotulo(d, 900, pulso + 55, "PULSO", 44, AMARELO)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1235, "POLEGAR + MINDINHO E DOBRA", int(46 * k) + 1, (255, 255, 255))


def c_compara(d, img, t, T):
    selo(d)
    braco(d, 290, 640, 0.7, T, tendao=1.0, junta=1.0, base=1150)
    k2 = pop(min(1, max(0, t - 0.8) / 0.5))
    if k2 > 0.05:
        braco(d, 790, 640, 0.7, T, tendao=0.0, junta=1.0, base=1150)
    rotulo(d, 290, 1185, "COM TENDÃO", 46, (170, 240, 120))
    if k2 > 0.05:
        rotulo(d, 790, 1185, "SEM TENDÃO", int(46 * k2) + 1, (255, 140, 130))
    k = pop(min(1, max(0, t - 1.4) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1250, "MÚSCULO PALMAR LONGO", int(44 * k) + 1, AMARELO)


def pessoa(d, x, y, cor):
    d.ellipse([x - 32, y - 120, x + 32, y - 56], fill=cor, outline=O, width=5)
    d.rounded_rectangle([x - 46, y - 50, x + 46, y + 70], radius=30, fill=cor, outline=O, width=5)


def c_estepe(d, img, t, T):
    selo(d)
    for i in range(7):
        x = 120 + i * 140
        k = pop(min(1, max(0, t - i * 0.08) / 0.4))
        if k < 0.05:
            continue
        sem = (i == 3)
        pessoa(d, x, 680, (150, 150, 160) if sem else (110, 200, 240))
        if sem and t > 0.8:
            rotulo(d, x, 800, "SEM", 40, (255, 140, 130))
    k = pop(min(1, max(0, t - 0.5) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 520 + 340, "1 EM CADA 7", int(60 * k) + 1, (255, 255, 255))
    # pneu estepe / tendão de reposição
    if t > 1.6:
        g = ease(min(1, (t - 1.6) / 0.6))
        cx, cy = 540, 1020
        d.rounded_rectangle([cx - 260, cy - 50, cx + 260, cy + 50], radius=40, fill=(250, 250, 245), outline=O, width=7)
        d.line([(cx - 220, cy), (cx - 220 + 440 * g, cy)], fill=TENDAO, width=34)
        d.line([(cx - 220, cy - 17), (cx - 220 + 440 * g, cy - 17)], fill=PELE2, width=4)
        rotulo(d, cx, cy - 100, "PEÇA DE REPOSIÇÃO", 46, (140, 230, 255))
    k = pop(min(1, max(0, t - 2.4) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1235, "MÚSCULO ESTEPE!", int(54 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="VOCÊ TEM?", titulo_y=400, desenho=g_teste, fundo=(VA1, VA2),
         fala="Faz isso agora: junta o polegar com o mindinho e dobra o pulso!"),
    dict(tipo="fato", titulo="APARECEU?", desenho=c_compara, fundo=((170, 110, 190), (40, 16, 54)),
         fala="Apareceu um tendão no meio? É de um músculo que muita gente nem tem!"),
    dict(tipo="fato", titulo="O ESTEPE", desenho=c_estepe, fundo=((210, 120, 70), (54, 22, 8)),
         fala="Uma em cada sete pessoas não tem. Ele vira peça de reposição em cirurgia. Músculo estepe!"),
    dict(tipo="cta", titulo="VOCÊ TEM?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(VA1, VA2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não apareceu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "tendao_pulso.mp4"))
