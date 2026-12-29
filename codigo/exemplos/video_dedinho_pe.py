"""Faz o teste: levanta SÓ o dedinho do pé, sem mexer os outros — quase ninguém consegue: os 4 sobem juntos
(CIÊNCIA BIZARRA #82). Sozinho e sem objeto, contagem 3-2-1, sem risco.
Fatos: o dedão tem um músculo extensor só dele (extensor longo do hálux); os outros quatro dedos são levantados pelo
mesmo músculo, o extensor longo dos dedos, que se divide em 4 tendões (Wikipedia "Extensor hallucis longus muscle" e
"Extensor digitorum longus muscle"; Kenhub "Dorsal muscles of the foot"; Healthline "Extensor digitorum longus").
Por isso o dedão sobe sozinho com facilidade e os outros tendem a subir em bloco."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #82"
F1 = (90, 200, 170); F2 = (15, 90, 80)
PELE = (240, 190, 150); PELE2 = (205, 150, 110); UNHA = (255, 225, 225)
SOMBRA = (60, 40, 40); TEND1 = (255, 205, 40); TEND4 = (60, 220, 255)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


DEDOS = [(-95, 70, 82), (-15, 62, 54), (42, 54, 48), (92, 46, 42), (135, 34, 36)]  # (x, comprimento, largura)


def pe_cima(d, cx, cy, s, T, sobe4=0.0, sobe_dedao=0.0, tendoes=0.0, destaque=False):
    """Pé direito visto de cima (dedos pra cima); (cx, cy) = centro da sola.
    sobe4 (0..1) levanta os 4 dedos menores juntos; sobe_dedao levanta o dedão; tendoes (0..1) mostra os tendões."""
    w = max(4, int(7 * s))
    d.rounded_rectangle([cx - 155 * s, cy - 150 * s, cx + 135 * s, cy + 270 * s], radius=int(135 * s), fill=PELE, outline=O, width=w)
    base = cy - 120 * s
    pontas = []
    for i, (x, comp, larg) in enumerate(DEDOS):
        sob = sobe_dedao if i == 0 else sobe4
        x0 = cx + x * s
        lift = sob * 34 * s
        top = base - comp * s - lift
        if sob > .05:
            el(d, x0, base - comp * .45 * s, larg * .45 * s, larg * .3 * s, SOMBRA, 0)
        d.rounded_rectangle([x0 - larg / 2 * s, top, x0 + larg / 2 * s, base + 40 * s - lift * .3], radius=int(larg / 2 * s), fill=PELE, outline=O, width=w)
        el(d, x0, top + larg * .45 * s, larg * .3 * s, larg * .28 * s, UNHA, max(2, w - 3))
        if sob > .5:
            for j in (-1, 1):
                d.line([(x0 + j * larg * .25 * s, top - 18 * s), (x0 + j * larg * .25 * s, top - 40 * s)], fill=(255, 255, 255), width=max(3, w - 2))
        pontas.append((x0, top))
    d.rectangle([cx - 145 * s, base, cx + 125 * s, base + 28 * s], fill=PELE)
    if tendoes > .02:
        ax, ay = cx - 10 * s, cy + 300 * s
        k = tendoes
        # dedão: tendão próprio (amarelo)
        x0, t0 = pontas[0]
        d.line([(ax - 40 * s, ay), (x0, t0 + 60 * s)], fill=O, width=int(22 * s)); d.line([(ax - 40 * s, ay), (x0, t0 + 60 * s)], fill=TEND1, width=int(12 * s))
        # os 4: um tronco que se divide (ciano)
        jx, jy = cx + 50 * s, cy + 40 * s
        d.line([(ax + 30 * s, ay), (jx, jy)], fill=O, width=int(30 * s)); d.line([(ax + 30 * s, ay), (jx, jy)], fill=TEND4, width=int(18 * s))
        for x0, t0 in pontas[1:]:
            d.line([(jx, jy), (x0, t0 + 50 * s)], fill=O, width=int(18 * s)); d.line([(jx, jy), (x0, t0 + 50 * s)], fill=TEND4, width=int(9 * s))
        el(d, jx, jy, 16 * s, 16 * s, TEND4, max(3, w - 3))
    if destaque:
        x0, t0 = pontas[4]
        r = (36 + 6 * math.sin(T * 6)) * s
        d.ellipse([x0 - r, t0 - r + 10 * s, x0 + r, t0 + r + 10 * s], outline=AMARELO, width=max(5, int(8 * s)))
    return pontas


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    tent = .25 * max(0, math.sin(T * 4))
    pts = pe_cima(d, 560, 880, 1.45, T, sobe4=tent if label else 0, destaque=True)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05:
            x0, t0 = pts[4]
            seta(d, 930, 560, x0 + 25, t0 - 20, AMARELO, 12)
            rotulo(d, 900, 520, "SÓ ESSE!", int(56 * k) + 1, AMARELO)
        k = pop(min(1, max(0, t - .8) / .5))
        if k > .05: rotulo(d, 540, 1245, "LEVANTA SÓ O DEDINHO!", int(54 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    s4 = ease(min(1, u / .5)) if u < 3.2 else 0
    sd = ease(min(1, max(0, u - 3.4) / .4))
    pe_cima(d, 540, 900, 1.4, T, sobe4=s4, sobe_dedao=sd)
    k = pop(min(1, u / .4))
    if k > .05 and u < 3.2: rotulo(d, 540, 505, "SUBIRAM OS 4 JUNTOS!", int(54 * k) + 1, (255, 255, 255))
    if u >= 3.2:
        k = pop(min(1, (u - 3.2) / .4))
        rotulo(d, 540, 505, "E O DEDÃO? SOZINHO!", int(54 * k) + 1, TEND1)


def c_motivo(d, img, t, T):
    selo(d)
    tk = min(1, max(0, t - .3) / .6)
    pe_cima(d, 540, 870, 1.05, T, sobe4=.6 + .4 * math.sin(T * 3) if t > 2.5 else 0, tendoes=tk)
    k = pop(min(1, max(0, t - .5) / .4))
    if k > .05:
        rotulo(d, 220, 560, "DEDÃO:", int(46 * k) + 1, TEND1)
        rotulo(d, 220, 615, "MÚSCULO PRÓPRIO", int(40 * k) + 1, TEND1)
    k = pop(min(1, max(0, t - 2.3) / .4))
    if k > .05:
        rotulo(d, 860, 560, "1 MÚSCULO", int(46 * k) + 1, TEND4)
        rotulo(d, 860, 615, "PRA 4 DEDOS", int(40 * k) + 1, TEND4)
    k = pop(min(1, max(0, t - 4.3) / .4))
    if k > .05: rotulo(d, 540, 1245, "PACOTE FECHADO!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="DEDINHO?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: levanta só o dedinho do pé, sem mexer os outros!"),
    dict(tipo="fato", titulo="SUBIU?", desenho=c_contagem, fundo=((255, 225, 160), (200, 110, 30)),
         fala="Três, dois, um... subiram os quatro juntos, né? E o dedão? Esse sobe sozinho, fácil!"),
    dict(tipo="fato", titulo="O MOTIVO", desenho=c_motivo, fundo=((225, 200, 255), (90, 50, 160)),
         fala="O dedão tem um músculo só dele pra subir. Os outros quatro dividem um músculo só, que puxa todos de uma vez. Pacote fechado!"),
    dict(tipo="cta", titulo="DEDINHO?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não conseguiu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "dedinho_pe.mp4"))
