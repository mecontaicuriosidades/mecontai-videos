"""Ácido do estômago (CIÊNCIA BIZARRA #9). Formato v3 + ESTRATÉGIA DA SEMANA 23/11.
Fatos (Scientific American "Why don't our digestive acids eat away our stomachs?"; Cleveland Clinic; livros de
fisiologia): o suco gástrico tem ácido clorídrico (HCl), o mesmo ácido do "ácido muriático" vendido para limpar
pedras e pisos (que é bem mais concentrado); o pH do estômago fica em ~1,5 a 3,5, ácido o bastante para corroer
metais como o zinco; a parede é protegida por uma camada de muco com bicarbonato; mesmo assim as células do
revestimento se gastam e são trocadas a cada ~3 a 5 dias."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #9"
ROSA = (235, 120, 140); ROSA2 = (190, 70, 100); ACIDO = (170, 240, 60); ACIDO2 = (120, 200, 40)
MUCO = (235, 235, 200); F1 = (70, 20, 50); F2 = (20, 5, 15)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def estomago(d, cx, cy, s=1.0, T=0.0, nivel=0.5, muco=False):
    """Estômago em forma de feijão/gota curvada, com o ácido borbulhando dentro."""
    # esôfago e saída
    d.line([(cx + 60 * s, cy - 260 * s), (cx + 40 * s, cy - 150 * s)], fill=ROSA2, width=max(6, int(46 * s)))
    d.line([(cx - 150 * s, cy + 100 * s), (cx - 240 * s, cy + 70 * s)], fill=ROSA2, width=max(6, int(40 * s)))
    pts = []
    for i in range(40):
        a = i / 40 * 6.283
        r = 1 + 0.12 * math.sin(a * 2 + 0.5) + 0.03 * math.sin(T * 2 + a * 3)
        pts.append((cx + math.cos(a) * 210 * s * r, cy + math.sin(a) * 160 * s * r))
    d.polygon(pts, fill=ROSA, outline=O)
    d.line(pts + [pts[0]], fill=O, width=max(3, int(8 * s)))
    # ácido dentro (parte de baixo)
    yl = cy + 140 * s - 280 * s * nivel
    inner = [(x * 0.82 + cx * 0.18, y * 0.82 + cy * 0.18) for (x, y) in pts]
    sub = [p for p in inner if p[1] > yl]
    if len(sub) > 2:
        d.polygon(sub, fill=ACIDO)
    for i in range(7):
        f = (T * 0.8 + i / 7) % 1
        bx = cx - 120 * s + i * 40 * s
        by = cy + 110 * s - 120 * s * f
        if by > yl:
            r = 10 * s
            d.ellipse([bx - r, by - r, bx + r, by + r], outline=ACIDO2, width=max(2, int(4 * s)))
    if muco:
        d.line(inner + [inner[0]], fill=MUCO, width=max(4, int(16 * s)))


def galao(d, x, y, s=1.0):
    """Galão genérico de produto de limpeza (sem marca)."""
    d.rounded_rectangle([x - 90 * s, y - 130 * s, x + 90 * s, y + 130 * s], 25, fill=(240, 240, 240), outline=O, width=6)
    d.rectangle([x - 30 * s, y - 175 * s, x + 30 * s, y - 130 * s], fill=(220, 60, 60), outline=O, width=5)
    d.rectangle([x - 70 * s, y - 40 * s, x + 70 * s, y + 70 * s], fill=AMARELO, outline=O, width=4)
    d.polygon([(x, y - 30 * s), (x + 40 * s, y + 55 * s), (x - 40 * s, y + 55 * s)], fill=(30, 30, 30))
    rotulo(d, x, y + 30 * s, "!", int(50 * s), AMARELO, traduzir=False)


def g_acido(d, img, t, T, label=True):
    etiqueta(d)
    estomago(d, 640, 880, 1.1, T, 0.45)
    galao(d, 240, 900, 0.95)
    rotulo(d, 425, 900, "=", 90, (255, 255, 255), traduzir=False)
    if label:
        kk = pop(min(1, max(0, t - 0.5) / 0.5))
        if kk > 0.05:
            rotulo(d, 640, 1170, "ÁCIDO CLORÍDRICO", int(46 * kk) + 1, ACIDO)


def c_metal(d, img, t, T):
    selo(d)
    # parafuso/chapa de metal que vai sendo corroída numa poça de ácido
    k = ease(t / 2.2)
    d.ellipse([170, 1000, 910, 1160], fill=ACIDO, outline=O, width=6)
    w = 220 * (1 - 0.55 * k)
    d.rectangle([540 - w / 2, 650 + 200 * k, 540 + w / 2, 1060], fill=(170, 175, 190), outline=O, width=6)
    for i in range(int(3 + 6 * k)):
        bx = 540 - w / 2 + (i * 53) % max(1, int(w))
        by = 1020 - ((T * 90 + i * 40) % 200)
        d.ellipse([bx - 12, by - 12, bx + 12, by + 12], outline=(255, 255, 255), width=4)
    kk = pop(min(1, max(0, t - 0.6) / 0.5))
    if kk > 0.05:
        rotulo(d, 540, 1230, "CORRÓI METAL", int(56 * kk) + 1, AMARELO)
        rotulo(d, 860, 640, "pH " + idioma.num(1.5, 1), int(56 * kk) + 1, ACIDO, traduzir=False)


def c_muco(d, img, t, T):
    selo(d)
    estomago(d, 540, 880, 1.2, T, 0.4, muco=t > 0.5)
    kk = pop(min(1, max(0, t - 0.6) / 0.5))
    if kk > 0.05:
        rotulo(d, 540, 600, "CAMADA DE MUCO", int(50 * kk) + 1, MUCO)
        seta(d, 540, 640, 470, 720, MUCO, 10)
        rotulo(d, 540, 1170, "CAPA DE CHUVA", int(46 * kk) + 1, CIANO)


def c_troca(d, img, t, T):
    selo(d)
    # parede do estômago em tijolinhos (células): os velhos caem, os novos entram
    k = (t / 2.6) % 1
    for r in range(4):
        for c in range(6):
            x = 150 + c * 135 + (r % 2) * 60
            y = 640 + r * 95
            velho = (r + c) % 3 == 0
            dy = 0
            cor = ROSA
            if velho:
                dy = 120 * ease(min(1, t / 1.6))
                cor = (150, 90, 100)
            d.rounded_rectangle([x, y + dy, x + 120, y + 80 + dy], 14, fill=cor, outline=O, width=4)
    kk = pop(min(1, max(0, t - 1.0) / 0.5))
    if kk > 0.05:
        rotulo(d, 540, 1180, "PAREDE NOVA", int(56 * kk) + 1, AMARELO)
        rotulo(d, 540, 1250, "A CADA 3 A 5 DIAS", int(46 * kk) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_acido(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="MURIÁTICO!", titulo_y=400, desenho=g_acido, fundo=(F1, F2),
         fala="Seu estômago tem o mesmo ácido do ácido muriático! E o fim é o mais louco."),
    dict(tipo="fato", titulo="CORRÓI METAL", desenho=c_metal, fundo=((40, 70, 30), (10, 20, 8)),
         fala="É o ácido clorídrico. Segue a Maia, porque fica mais louco: ele corrói metal."),
    dict(tipo="fato", titulo="CAPA DE MUCO", desenho=c_muco, fundo=((60, 40, 90), (15, 10, 25)),
         fala="Por que ele não se digere? Uma capa de muco cobre a parede."),
    dict(tipo="fato", titulo="REFORMA", desenho=c_troca, fundo=((90, 50, 30), (25, 12, 8)),
         fala="Mas a parede se gasta, e ele troca o forro a cada três a cinco dias. Obra sem fim!"),
    dict(tipo="cta", titulo="MURIÁTICO!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520, desenho=c_cta,
         fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra. E lembra: seu estômago..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "estomago_acido.mp4"))
