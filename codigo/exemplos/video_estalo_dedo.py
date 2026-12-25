"""Seu corpo NÃO deixa você estalar o MESMO dedo duas vezes seguidas (CIÊNCIA BIZARRA #70).
Gancho "IMPOSSÍVEL", sozinho e sem objeto (só os dedos de uma mão), contagem 3-2-1, "sem forçar", sem risco.
Fatos: o estalo da junta do dedo vem de uma bolha de gás que se forma de repente no líquido da articulação (líquido
sinovial) quando a junta se separa — filmado em ressonância magnética em tempo real (Kawchuk et al., PLoS ONE 2015,
University of Alberta; Science News "Researchers pull fingers to solve why knuckles crack"). Depois do estalo existe um
"período refratário" de uns 20 minutos, enquanto o gás volta a se dissolver no líquido, e nesse tempo a mesma junta não
estala de novo (Unsworth, Dowson & Wright, Annals of the Rheumatic Diseases 1971; Wikipedia "Joint cracking").
O vídeo NÃO dá conselho de saúde (nada sobre artrite)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #70"
F1 = (150, 110, 230); F2 = (55, 25, 120)
PELE = (238, 185, 145); PELE2 = (215, 155, 115); UNHA = (250, 220, 210)
OSSO = (245, 240, 220); LIQ = (150, 215, 245); VERM = (235, 60, 60)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def mao_estala(d, cx, cy, s, T, puxa=0.0):
    """Mão de lado, dedos esticados pra direita; a outra mão puxa de leve o indicador (puxa 0..1)."""
    w = max(5, int(8 * s))
    # palma
    d.rounded_rectangle([cx - 170 * s, cy - 90 * s, cx + 20 * s, cy + 110 * s], radius=int(60 * s), fill=PELE, outline=O, width=w)
    # dedos (3 de baixo)
    for k in range(3):
        y = cy + (5 + k * 35) * s
        d.rounded_rectangle([cx, y - 16 * s, cx + 190 * s, y + 16 * s], radius=int(16 * s), fill=PELE, outline=O, width=max(3, w - 2))
    # indicador, que estica um pouco quando puxa
    dx = 22 * puxa * s
    y = cy - 45 * s
    d.rounded_rectangle([cx, y - 22 * s, cx + 115 * s, y + 22 * s], radius=int(22 * s), fill=PELE, outline=O, width=w)
    d.rounded_rectangle([cx + 105 * s + dx, y - 22 * s, cx + 235 * s + dx, y + 22 * s], radius=int(22 * s), fill=PELE, outline=O, width=w)
    d.rounded_rectangle([cx + 195 * s + dx, y - 14 * s, cx + 228 * s + dx, y + 8 * s], radius=int(8 * s), fill=UNHA, outline=O, width=max(3, w - 4))
    # vãozinho da junta
    jx = cx + 110 * s + dx / 2
    # polegar
    d.rounded_rectangle([cx - 60 * s, cy - 130 * s, cx + 60 * s, cy - 90 * s], radius=int(20 * s), fill=PELE, outline=O, width=w)
    # mão que puxa (punho fechado segurando a ponta)
    px = cx + 250 * s + dx
    el(d, px, y, 60 * s, 52 * s, PELE2, w)
    for k in range(3):
        d.arc([px - 40 * s, y - 40 * s + k * 22 * s, px + 10 * s, y - 10 * s + k * 22 * s], 90, 270, fill=O, width=max(3, w - 4))
    return jx, y


def crec(d, x, y, k, txt="CREC!"):
    if k < .05: return
    r = 80 * k
    pts = []
    for i in range(16):
        a = i * math.pi / 8
        rr = r if i % 2 == 0 else r * .55
        pts.append((x + math.cos(a) * rr * 1.5, y + math.sin(a) * rr))
    d.polygon(pts, fill=AMARELO, outline=O, width=6)
    rotulo(d, x, y, txt, int(44 * k) + 1, (255, 255, 255))


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    u = (T * .8) % 1
    puxa = ease(min(1, u / .5)) if u < .6 else 0
    jx, jy = mao_estala(d, 400, 900, 1.3, T, puxa)
    if .5 < u < .8: crec(d, jx, jy - 140, pop(min(1, (u - .5) / .12)))
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1250, "ESTALA, SEM FORÇAR!", int(56 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    # 1ª vez: estalou
    jx, jy = mao_estala(d, 200, 760, .75, T, puxa=1)
    crec(d, jx, jy - 95, pop(min(1, u / .3)) * .8)
    rotulo(d, 330, 980, "1ª VEZ", 48, (190, 255, 200))
    # 2ª vez: nada
    if u > .9:
        k = pop(min(1, (u - .9) / .4))
        jx, jy = mao_estala(d, 590, 1080, .75, T, puxa=.6 + .4 * math.sin(T * 8) ** 2)
        rotulo(d, 720, 1000, "...", int(70 * k) + 1, (255, 255, 255), traduzir=False)
        cx, cy = 900, 900
        for a, b in (((-50, -50), (50, 50)), ((50, -50), (-50, 50))):
            d.line([(cx + a[0] * k, cy + a[1] * k), (cx + b[0] * k, cy + b[1] * k)], fill=O, width=30)
            d.line([(cx + a[0] * k, cy + a[1] * k), (cx + b[0] * k, cy + b[1] * k)], fill=VERM, width=18)
        rotulo(d, 720, 1235, "NÃO SAI!", int(56 * k) + 1, AMARELO)


def junta(d, cx, cy, T, bolha=0.0):
    """Corte da junta do dedo: dois ossos, cápsula com líquido e a bolha de gás."""
    d.rounded_rectangle([cx - 300, cy - 150, cx + 300, cy + 150], radius=120, fill=PELE, outline=O, width=8)
    el(d, cx, cy, 120, 120, LIQ, 7)
    # osso de cada lado
    d.rounded_rectangle([cx - 285, cy - 60, cx - 40, cy + 60], radius=50, fill=OSSO, outline=O, width=7)
    el(d, cx - 45, cy, 40, 75, OSSO, 7)
    d.rounded_rectangle([cx + 40, cy - 60, cx + 285, cy + 60], radius=50, fill=OSSO, outline=O, width=7)
    el(d, cx + 45, cy, 40, 75, OSSO, 7)
    d.rectangle([cx - 281, cy - 52, cx - 60, cy + 52], fill=OSSO)
    d.rectangle([cx + 60, cy - 52, cx + 281, cy + 52], fill=OSSO)
    if bolha > .05:
        r = 46 * bolha
        el(d, cx, cy - 85, r, r, (255, 255, 255), 6)
        el(d, cx - r * .3, cy - 85 - r * .3, r * .25, r * .25, LIQ, 0)


def relogio(d, cx, cy, r, prog):
    el(d, cx, cy, r, r, (255, 255, 255), 8)
    d.pieslice([cx - r + 10, cy - r + 10, cx + r - 10, cy + r - 10], -90, -90 + 360 * prog, fill=(255, 215, 120))
    d.line([(cx, cy), (cx, cy - r * .7)], fill=O, width=8)
    a = math.radians(-90 + 360 * prog)
    d.line([(cx, cy), (cx + math.cos(a) * r * .55, cy + math.sin(a) * r * .55)], fill=O, width=10)
    el(d, cx, cy, 10, 10, O, 0)


def c_bolha(d, img, t, T):
    selo(d)
    b = ease(min(1, max(0, t - .4) / .5))
    junta(d, 540, 760, T, bolha=b)
    k = pop(min(1, max(0, t - .6) / .4))
    if k > .05: rotulo(d, 540, 560, "BOLHA DE GÁS!", int(54 * k) + 1, (255, 255, 255))
    k = ease(min(1, max(0, t - 2.4) / .5))
    if k > .05:
        relogio(d, 540, 1060, 110 * k, min(1, max(0, t - 2.4) / 2.5))
    k = pop(min(1, max(0, t - 2.8) / .4))
    if k > .05: rotulo(d, 540, 1238, "RECARGA: ~20 MIN", int(56 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="DE NOVO?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Seu corpo NÃO deixa você estalar o mesmo dedo duas vezes seguidas! Estala um, sem forçar!"),
    dict(tipo="fato", titulo="ESTALOU?", desenho=c_contagem, fundo=((255, 190, 120), (200, 80, 40)),
         fala="Três, dois, um... estalou? Agora o mesmo dedo de novo... não sai!"),
    dict(tipo="fato", titulo="A BOLHA", desenho=c_bolha, fundo=((140, 220, 200), (20, 110, 100)),
         fala="O estalo é uma bolha de gás nascendo dentro da junta. E ela leva uns vinte minutos pra sumir. Recarga lenta!"),
    dict(tipo="cta", titulo="DE NOVO?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! E lembra..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "estalo_dedo.mp4"))
