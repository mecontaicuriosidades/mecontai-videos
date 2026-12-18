"""Faz o teste: sopra na mão com a boca aberta (quente) e depois de biquinho (frio) (CIÊNCIA BIZARRA #50).
Teste de BOCA/sopro, contagem 3-2-1, sem risco (um sopro só de cada).
Fatos: o ar sai da boca perto da temperatura do corpo; devagar, o calor e a umidade passam pra mão; de biquinho o jato é
rápido, leva embora o ar aquecido junto da pele e arrasta (entranha) o ar mais fresco em volta (BBC Science Focus, "Why
does blowing hard on our hands cool them but just breathing on them warm them?"; University of Sydney, School of Physics)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #50"
T1 = (70, 205, 190); T2 = (6, 66, 92)
PELE = (150, 96, 66); PELE2 = (118, 72, 48); CAB = (34, 26, 34); QUENTE = (255, 120, 70); FRIO = (130, 220, 255); LABIO = (200, 90, 90)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def cabeca(d, cx, cy, s, T, bico):
    """Perfil olhando pra direita. Retorna o ponto da boca."""
    w = max(4, int(8 * s))
    membro(d, [(cx - 30 * s, cy + 80 * s), (cx - 46 * s, cy + 165 * s)], 78 * s, PELE)
    for x, y, r in ((-70, -70, 74), (-110, 0, 62), (-20, -112, 66), (40, -108, 48), (-96, 60, 46)):  # cabelo cacheado
        d.ellipse([cx + (x - r) * s, cy + (y - r) * s, cx + (x + r) * s, cy + (y + r) * s], fill=CAB, outline=O, width=w)
    d.ellipse([cx - 95 * s, cy - 110 * s, cx + 105 * s, cy + 125 * s], fill=PELE, outline=O, width=w)
    for x, y, r in ((-70, -62, 58), (-20, -100, 46), (36, -102, 34), (-96, 4, 40)):
        d.ellipse([cx + (x - r) * s, cy + (y - r) * s, cx + (x + r) * s, cy + (y + r) * s], fill=CAB)
    n = [(cx + 98 * s, cy - 22 * s), (cx + 140 * s, cy + 14 * s), (cx + 98 * s, cy + 24 * s)]
    d.polygon(n, fill=PELE); d.line(n, fill=O, width=w, joint="curve")
    d.ellipse([cx - 46 * s, cy - 14 * s, cx - 4 * s, cy + 42 * s], fill=PELE2, outline=O, width=w)  # orelha
    ex, ey = cx + 52 * s, cy - 30 * s
    if T % 2.7 < .12: d.line([(ex - 18 * s, ey), (ex + 18 * s, ey)], fill=O, width=w)
    else:
        d.ellipse([ex - 20 * s, ey - 24 * s, ex + 20 * s, ey + 24 * s], fill=(255, 255, 255), outline=O, width=max(3, w - 3))
        d.ellipse([ex - 2 * s, ey - 11 * s, ex + 17 * s, ey + 13 * s], fill=O)
    if bico:
        d.ellipse([cx + 22 * s, cy + 34 * s, cx + 78 * s, cy + 82 * s], fill=(176, 110, 80))  # bochecha cheia
        d.rounded_rectangle([cx + 82 * s, cy + 46 * s, cx + 132 * s, cy + 82 * s], radius=int(16 * s), fill=LABIO, outline=O, width=w)
        d.ellipse([cx + 119 * s, cy + 55 * s, cx + 133 * s, cy + 73 * s], fill=O)
        return cx + 138 * s, cy + 64 * s
    d.ellipse([cx + 38 * s, cy + 34 * s, cx + 118 * s, cy + 112 * s], fill=(110, 26, 40), outline=LABIO, width=int(13 * s))
    d.ellipse([cx + 54 * s, cy + 78 * s, cx + 104 * s, cy + 104 * s], fill=(240, 110, 120))
    return cx + 122 * s, cy + 72 * s


def mao_lado(d, cx, cy, s, cor=PELE):
    """Mão aberta de lado, palma virada pra esquerda (pro sopro)."""
    membro(d, [(cx + 14 * s, cy + 60 * s), (cx + 50 * s, cy + 150 * s)], 66 * s, cor)
    membro(d, [(cx, cy - 20 * s), (cx + 10 * s, cy + 60 * s)], 62 * s, cor)
    membro(d, [(cx - 4 * s, cy - 30 * s), (cx - 14 * s, cy - 92 * s), (cx - 4 * s, cy - 150 * s)], 36 * s, cor)
    membro(d, [(cx + 4 * s, cy + 46 * s), (cx - 42 * s, cy + 22 * s), (cx - 56 * s, cy - 22 * s)], 32 * s, cor)


def quente(d, x0, x1, y, T, s=1.0):
    for j in (-1, 0, 1):
        pts = []
        n = 26
        for k in range(n + 1):
            u = k / n; x = x0 + (x1 - x0) * u
            pts.append((x, y + j * (16 + 46 * u) * s + math.sin(u * 13 - T * 7 + j) * 12 * s))
        d.line(pts, fill=O, width=int(24 * s), joint="curve"); d.line(pts, fill=QUENTE if j else (255, 190, 90), width=int(14 * s), joint="curve")


def jato(d, x0, x1, y, T, s=1.0):
    d.polygon([(x0, y - 10 * s), (x1, y - 34 * s), (x1, y + 34 * s), (x0, y + 10 * s)], fill=(70, 150, 225))
    for i in range(9):
        u = (T * 2.6 + i / 9) % 1; x = x0 + (x1 - x0 - 60 * s) * u; yy = y + ((i % 3) - 1) * (6 + 18 * u) * s
        d.line([(x, yy), (x + 60 * s, yy)], fill=(235, 250, 255) if i % 2 else FRIO, width=int(9 * s))


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    for y0, c in ((560, (150, 40, 60)), (888, (26, 60, 140))):
        d.rounded_rectangle([40, y0, 1040, y0 + 310], radius=40, fill=c, outline=O, width=8)
    mx, my = cabeca(d, 225, 700, .88, T, False); quente(d, mx + 10, 790, my, T); mao_lado(d, 860, 735, .88)
    mx, my = cabeca(d, 225, 1030, .88, T, True); jato(d, mx + 6, 800, my, T); mao_lado(d, 860, 1065, .88)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05:
            rotulo(d, 560, 615, "BOCA ABERTA", int(48 * k) + 1, (255, 205, 150)); rotulo(d, 560, 945, "BIQUINHO", int(48 * k) + 1, FRIO)
            rotulo(d, 640, 1245, "SOPRA NA MÃO!", int(58 * k) + 1, AMARELO)


def palma(d, cx, cy, s, cor, cor2, T):
    membro(d, [(cx, cy + 90 * s), (cx, cy + 250 * s)], 130 * s, cor)
    for x, a, l in ((-78, -12, 160), (-27, -4, 195), (26, 4, 185), (76, 13, 140)):
        an = math.radians(a); x0, y0 = cx + x * s, cy - 60 * s
        membro(d, [(x0, y0), (x0 + math.sin(an) * l * s, y0 - math.cos(an) * l * s)], 48 * s, cor)
    sx = 1 if cor == QUENTE else -1
    membro(d, [(cx + sx * 62 * s, cy + 60 * s), (cx + sx * 150 * s, cy - 2 * s), (cx + sx * 176 * s, cy - 56 * s)], 50 * s, cor)
    d.rounded_rectangle([cx - 108 * s, cy - 92 * s, cx + 108 * s, cy + 124 * s], radius=int(58 * s), fill=cor, outline=O, width=8)
    for x in (-78, -27, 26, 76): d.ellipse([cx + (x - 20) * s, cy - 102 * s, cx + (x + 20) * s, cy - 62 * s], fill=cor)
    d.ellipse([cx + (sx * 84 - 24) * s, cy + 22 * s, cx + (sx * 84 + 24) * s, cy + 80 * s], fill=cor)
    d.arc([cx - 84 * s, cy - 40 * s, cx + 84 * s, cy + 120 * s], 200, 320, fill=cor2, width=int(8 * s))


def floco(d, x, y, r, a):
    for k in range(3):
        b = a + k * math.pi / 3; dx, dy = math.cos(b) * r, math.sin(b) * r
        d.line([(x - dx, y - dy), (x + dx, y + dy)], fill=O, width=15)
    for k in range(3):
        b = a + k * math.pi / 3; dx, dy = math.cos(b) * r, math.sin(b) * r
        d.line([(x - dx, y - dy), (x + dx, y + dy)], fill=(255, 255, 255), width=7)


def c_sentiu(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    palma(d, 280, 910, 1.0, QUENTE, (210, 70, 40), T)
    for k in range(3):
        pts = [(130 + k * 130 + math.sin(u * 1.1 + T * 6) * 14, 610 - u * 9) for u in range(11)]
        d.line(pts, fill=(255, 230, 120), width=12, joint="curve")
    k = pop(min(1, (t - 1.5) / .35)); rotulo(d, 280, 925, "QUENTE", int(56 * k) + 1)
    if t > 2.05:
        palma(d, 800, 910, 1.0, (110, 190, 245), (60, 120, 200), T)
        for i, (x, y) in enumerate(((650, 590), (800, 545), (960, 600), (1010, 1080))): floco(d, x, y + 8 * math.sin(T * 3 + i), 32, T + i)
        k = pop(min(1, (t - 2.05) / .35)); rotulo(d, 800, 925, "FRIO", int(64 * k) + 1)
    k = pop(min(1, max(0, t - 3.0) / .4))
    if k > .05: rotulo(d, 540, 1235, "DA MESMA BOCA!", int(60 * k) + 1, AMARELO)


def c_jato(d, img, t, T):
    selo(d)
    mx, my = cabeca(d, 215, 800, 1.3, T, True)
    jato(d, mx + 8, 880, my, T, 1.25); mao_lado(d, 955, my + 30, 1.25)
    k = pop(min(1, max(0, t - .9) / .4))
    if k > .05: rotulo(d, 600, 1150, "SOPRO RÁPIDO", int(50 * k) + 1)
    if t > 2.0:
        for sy in (-1, 1):  # ar fresco sendo puxado pro jato
            for i in range(3):
                u = (T * .9 + i / 3) % 1; x0 = 470 + i * 130
                pts = [(x0 + v * 10, my + sy * (205 - 150 * (v / 10) ** .8)) for v in range(11)]
                n = max(2, int(3 + 9 * u)); d.line(pts[:n], fill=O, width=24, joint="curve"); d.line(pts[:n], fill=(170, 255, 235), width=12, joint="curve")
                ex, ey = pts[:n][-1]
                d.polygon([(ex - 24, ey - sy * -4), (ex + 26, ey - sy * -4), (ex + 6, ey - sy * 34)], fill=(170, 255, 235), outline=O)
        k = pop(min(1, (t - 2.0) / .4)); rotulo(d, 640, 600, "PUXA O AR FRESCO", int(54 * k) + 1, (170, 255, 235))
    k = pop(min(1, max(0, t - 4.2) / .4))
    if k > .05: rotulo(d, 540, 1235, "AR-CONDICIONADO DE BOCA!", int(52 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="SOPRA!", titulo_y=400, desenho=g_teste, fundo=(T1, T2),
         fala="Sopra na sua mão com a boca bem aberta! Agora faz biquinho e sopra de novo!"),
    dict(tipo="fato", titulo="SENTIU?", desenho=c_sentiu, fundo=((250, 190, 90), (150, 60, 70)),
         fala="Três, dois, um... quente e frio! E os dois saíram da mesma boca!"),
    dict(tipo="fato", titulo="O TRUQUE", desenho=c_jato, fundo=((120, 100, 210), (28, 20, 84)),
         fala="No biquinho, o sopro sai rápido e puxa o ar fresco em volta! Ar-condicionado de boca!"),
    dict(tipo="cta", titulo="SOPRA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(T1, T2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não sentiu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "sopro.mp4"))
