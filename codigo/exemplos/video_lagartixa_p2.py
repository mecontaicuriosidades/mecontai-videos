"""Lagartixa, Parte 2 (BICHOS INSANOS #22). Formato v3 + ESTRATÉGIA DA SEMANA 07/12
(Parte 2 abre com o fato mais forte e funciona sozinha; "a Parte 1 está no canal" só no fim).
Fatos: a maioria das lagartixas (gekkonídeos, como a lagartixa-de-parede) não tem pálpebra móvel; o olho é coberto
por uma escama transparente fixa (o "óculos"/espetáculo) e elas limpam o olho lambendo com a língua (Scholastic
Scope 2020; San Diego Zoo; exceções: lagartixa-leopardo e parentes têm pálpebra). Quando um predador pega, a
lagartixa solta o rabo (autotomia) e o rabo solto continua pulando e se mexendo sozinho; num estudo com
lagartixas-leopardo, rabos soltos se mexeram por até ~30 minutos (Higham & Russell, Biology Letters 2010;
National Geographic "The dance of the disembodied gecko tail", 2009). Importa desenhos de video_lagartixa_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma
from video_lagartixa_p1 import lagartixa, selo, SERIE, PELE, PELE2, PINTA

VERDE1 = (60, 140, 90); VERDE2 = (10, 34, 22)
LINGUA = (235, 110, 140)


def etiqueta(d, parte="P2"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def cabeca_perfil(d, cx, cy, s, T, lambe=True):
    """Cabeça da lagartixa de perfil (virada à direita) com olho grande; a língua sobe e lambe o olho."""
    # pescoço/corpo saindo pela esquerda
    d.polygon([(cx - 420 * s, cy + 60 * s), (cx - 120 * s, cy - 60 * s), (cx - 60 * s, cy + 150 * s),
               (cx - 420 * s, cy + 230 * s)], fill=PELE, outline=O)
    for px, py in ((-330, 140), (-240, 90), (-280, 190)):
        r = 14 * s
        d.ellipse([cx + px * s - r, cy + py * s - r, cx + px * s + r, cy + py * s + r], fill=PINTA)
    # cabeça
    d.ellipse([cx - 200 * s, cy - 150 * s, cx + 230 * s, cy + 150 * s], fill=PELE, outline=O, width=max(4, int(8 * s)))
    # boca
    d.arc([cx - 60 * s, cy - 20 * s, cx + 235 * s, cy + 110 * s], 0, 120, fill=O, width=max(3, int(7 * s)))
    # olho grande
    ex, ey, r = cx + 20 * s, cy - 40 * s, 70 * s
    d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(230, 190, 80), outline=O, width=max(3, int(7 * s)))
    pul = 10 * s + 8 * s * abs(math.sin(T * 0.7))
    d.rounded_rectangle([ex - pul / 2, ey - r * 0.8, ex + pul / 2, ey + r * 0.8], radius=int(pul / 2), fill=O)
    d.arc([ex - r * 0.7, ey - r * 0.7, ex + r * 0.2, ey + r * 0.2], 200, 260, fill=(255, 255, 255), width=max(3, int(8 * s)))
    if lambe:
        f = (T * 0.9 + 0.35) % 1
        u = math.sin(math.pi * min(1, f / 0.7)) if f < 0.7 else 0
        if u > 0.02:
            bx, by = cx + 200 * s, cy + 60 * s
            tx = bx + (ex + 40 * s - bx) * u
            ty = by + (ey - 10 * s - by) * u
            mx, my = bx + 110 * s * u, by - 10 * s
            d.line([(bx, by), (mx, my), (tx, ty)], fill=O, width=max(8, int(40 * s)), joint="curve")
            d.line([(bx, by), (mx, my), (tx, ty)], fill=LINGUA, width=max(5, int(28 * s)), joint="curve")
            rr = 20 * s
            d.ellipse([tx - rr, ty - rr, tx + rr, ty + rr], fill=LINGUA, outline=O, width=max(2, int(5 * s)))
    return ex, ey, r


def g_lambe(d, img, t, T, label=True):
    etiqueta(d)
    cabeca_perfil(d, 600, 860, 1.25, T)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1210, "NO PRÓPRIO OLHO", int(60 * k) + 1, AMARELO)


def c_escama(d, img, t, T):
    selo(d)
    ex, ey, r = 540, 830, 230
    d.ellipse([ex - r - 60, ey - r - 40, ex + r + 60, ey + r + 40], fill=PELE, outline=O, width=8)
    d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(230, 190, 80), outline=O, width=8)
    d.rounded_rectangle([ex - 25, ey - r * 0.8, ex + 25, ey + r * 0.8], radius=25, fill=O)
    # escama transparente (só contorno e reflexo)
    d.ellipse([ex - r - 18, ey - r - 18, ex + r + 18, ey + r + 18], outline=(200, 245, 255), width=10)
    d.arc([ex - r + 30, ey - r + 30, ex + r - 30, ey + r - 30], 200, 250, fill=(255, 255, 255), width=14)
    # língua passando feito limpador
    a = -0.9 + 1.8 * (0.5 + 0.5 * math.sin(T * 3))
    x1, y1 = ex + math.sin(a) * (r + 10), ey - math.cos(a) * (r + 10)
    d.line([(ex, ey + r + 20), (x1, y1)], fill=O, width=40)
    d.line([(ex, ey + r + 20), (x1, y1)], fill=LINGUA, width=28)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1150, "SEM PÁLPEBRA", int(56 * k) + 1, AMARELO)
        rotulo(d, 540, 1220, "ESCAMA TRANSPARENTE NO OLHO", int(40 * k) + 1, (255, 255, 255))


def c_rabo(d, img, t, T):
    # lagartixa fugindo pra esquerda, rabo solto pulando à direita
    fx = 300 - 60 * min(1, t / 3)
    lagartixa(d, fx, 760, 0.9, T, ang=-math.pi / 2, rabo=False)
    cx, cy = 780, 920
    pts = [(cx - 160 + i * 22, cy + 70 * math.sin(i / 2.2 + T * 9) * (0.4 + i / 14)) for i in range(15)]
    for i in range(len(pts) - 1):
        w = max(6, 34 - i * 2)
        d.line([pts[i], pts[i + 1]], fill=O, width=w + 8)
    for i in range(len(pts) - 1):
        w = max(4, 34 - i * 2)
        d.line([pts[i], pts[i + 1]], fill=PELE, width=w)
    for k in range(3):
        ang = T * 4 + k * 2.1
        x = cx + math.cos(ang) * 230
        y = cy - 140 + math.sin(ang) * 40
        d.line([(x - 20, y), (x + 20, y)], fill=(255, 255, 255), width=5)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 780, 700, "TUM! TUM!", int(50 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1150, "ATÉ 30 MIN SE MEXENDO", int(54 * k) + 1, AMARELO)
        rotulo(d, 540, 1222, "SOZINHO!", int(46 * k) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_lambe(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="LAMBIDA!", titulo_y=400, desenho=g_lambe, fundo=(VERDE1, VERDE2),
         fala="Essa lagartixa lambe o próprio olho!"),
    dict(tipo="fato", titulo="O MOTIVO", desenho=c_escama, fundo=((150, 100, 50), (36, 22, 10)),
         fala="Ela não tem pálpebra: uma escama transparente cobre o olho, e a língua é o limpador."),
    dict(tipo="fato", titulo="O RABO", desenho=c_rabo, fundo=((60, 80, 150), (12, 16, 40)),
         fala="E se perde o rabo, ele fica pulando sozinho por até meia hora. Isca perfeita!"),
    dict(tipo="cta", titulo="LAMBIDA!", titulo_y=400, subtitulo="Parte 1 no canal", subtitulo_y=520,
         desenho=c_cta, fundo=(VERDE1, VERDE2),
         fala="Parte um no canal! Segue pra ver o próximo Bichos Insanos amanhã! Porque essa lagartixa..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "lagartixa_p2.mp4"))
