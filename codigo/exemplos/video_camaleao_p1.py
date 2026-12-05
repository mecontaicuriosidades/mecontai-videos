"""Camaleão, Parte 1 (BICHOS INSANOS #20). Formato v3 + ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, selo visual sem fala, 1 frase de opinião da MAIA). Convite sem a palavra proibida.
Fatos (Anderson, Scientific Reports 2016 "Scaling of ballistic tongue projection in chameleons"; Brown University
News 04/01/2016; National Geographic 05/01/2016; Smithsonian): no camaleão minúsculo Rhampholeon spinosus a língua
chega a ~264 vezes a aceleração da gravidade — pela comparação dos autores, de 0 a 60 mph (~97 km/h) em um
centésimo de segundo — e estica até ~2,5 vezes o comprimento do corpo; a língua é lançada de forma balística
(energia elástica guardada nos tecidos e solta de uma vez, como um estilingue/catapulta)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "BICHOS INSANOS #20"
MATA1 = (60, 140, 70); MATA2 = (10, 34, 18)
VERDE = (110, 200, 80); VERDE2 = (60, 140, 50); GALHO = (120, 80, 45); LINGUA = (245, 110, 140)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def galho(d, x0, x1, y, s=1.0):
    d.rounded_rectangle([x0, y - 18 * s, x1, y + 18 * s], radius=int(18 * s), fill=GALHO, outline=O, width=5)
    for i in range(3):
        x = x0 + (x1 - x0) * (0.25 + i * 0.3)
        d.ellipse([x - 30 * s, y - 60 * s, x + 30 * s, y - 20 * s], fill=VERDE2, outline=O, width=3)


def camaleao(d, cx, cy, s, T, lingua=0.0, alvo=None, cor=VERDE, cor2=VERDE2, lado=1, olho_ang=None):
    """Camaleão de lado em cima de um galho (cy = linha do galho). lingua 0..1 = fração até o alvo.
    Devolve a ponta da língua."""
    L = lado
    # rabo enrolado
    tx = cx - L * 170 * s
    for i in range(3):
        r = (60 - i * 18) * s
        d.arc([tx - r, cy - 40 * s - r, tx + r, cy - 40 * s + r], 0, 300, fill=cor2, width=max(4, int(22 * s)))
    d.line([(tx + L * 40 * s, cy - 90 * s), (cx - L * 80 * s, cy - 110 * s)], fill=cor2, width=max(4, int(26 * s)))
    # pernas
    for dx in (-70, 60):
        x = cx + L * dx * s
        d.line([(x, cy - 80 * s), (x + L * 15 * s, cy - 10 * s)], fill=cor2, width=max(4, int(20 * s)))
        d.ellipse([x - 5 * s, cy - 25 * s, x + 35 * s, cy + 5 * s], fill=cor2, outline=O, width=3)
    # corpo
    d.ellipse([cx - 120 * s, cy - 200 * s, cx + 110 * s, cy - 60 * s], fill=cor, outline=O, width=6)
    # crista nas costas
    for i in range(6):
        x = cx - L * (90 - i * 32) * s
        d.polygon([(x - 12 * s, cy - 190 * s), (x, cy - 220 * s), (x + 12 * s, cy - 190 * s)], fill=cor2, outline=O)
    # listras
    for i in range(3):
        x = cx + L * (-60 + i * 50) * s
        d.line([(x, cy - 180 * s), (x - L * 10 * s, cy - 80 * s)], fill=cor2, width=max(3, int(8 * s)))
    # cabeça
    hx = cx + L * 140 * s
    d.polygon([(cx + L * 70 * s, cy - 200 * s), (hx + L * 80 * s, cy - 130 * s), (cx + L * 80 * s, cy - 70 * s)],
              fill=cor, outline=O)
    d.polygon([(cx + L * 50 * s, cy - 195 * s), (cx + L * 110 * s, cy - 250 * s), (cx + L * 130 * s, cy - 175 * s)],
              fill=cor2, outline=O)
    # olho-torre
    ex, ey = hx + L * 5 * s, cy - 150 * s
    d.ellipse([ex - 38 * s, ey - 38 * s, ex + 38 * s, ey + 38 * s], fill=cor2, outline=O, width=5)
    a = olho_ang if olho_ang is not None else (0.4 * math.sin(T * 1.7))
    px, py = ex + L * math.cos(a) * 18 * s, ey + math.sin(a) * 18 * s
    d.ellipse([px - 11 * s, py - 11 * s, px + 11 * s, py + 11 * s], fill=O)
    # boca e língua
    bx, by = hx + L * 75 * s, cy - 125 * s
    d.line([(cx + L * 100 * s, cy - 115 * s), (bx, by)], fill=O, width=max(2, int(5 * s)))
    if lingua > 0.01 and alvo is not None:
        lx = bx + (alvo[0] - bx) * lingua
        ly = by + (alvo[1] - by) * lingua
        d.line([(bx, by), (lx, ly)], fill=LINGUA, width=max(4, int(14 * s)))
        d.ellipse([lx - 22 * s, ly - 22 * s, lx + 22 * s, ly + 22 * s], fill=LINGUA, outline=O, width=4)
        return lx, ly
    return bx, by


def inseto(d, x, y, s, T, pego=False):
    if not pego:
        for k in (-1, 1):
            a = math.sin(T * 30) * 0.5
            d.ellipse([x + k * 10 * s - 30 * s, y - 40 * s - a * 10 * s, x + k * 10 * s + 30 * s, y - 5 * s],
                      outline=(220, 240, 255), width=3)
    d.ellipse([x - 25 * s, y - 15 * s, x + 25 * s, y + 15 * s], fill=(70, 60, 40), outline=O, width=4)
    d.ellipse([x + 15 * s, y - 12 * s, x + 35 * s, y + 8 * s], fill=(70, 60, 40), outline=O, width=3)


def ciclo_lingua(T, vel=0.8):
    f = (T * vel) % 1
    if f < 0.55: return 0.0
    if f < 0.62: return ease((f - 0.55) / 0.07)
    if f < 0.75: return 1.0
    return max(0.0, 1 - (f - 0.75) / 0.2)


def g_lingua(d, img, t, T, label=True):
    etiqueta(d)
    galho(d, 60, 560, 1020)
    alvo = (900, 760)
    lg = ciclo_lingua(T)
    camaleao(d, 260, 1020, 1.05, T, lingua=lg, alvo=alvo)
    inseto(d, alvo[0], alvo[1] + math.sin(T * 3) * 8, 1.2, T, pego=lg > 0.95)
    if lg > 0.9:
        for k in range(4):
            d.line([(600 + k * 60, 800 + k * 10), (660 + k * 60, 790 + k * 10)], fill=(255, 255, 255), width=5)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 600, 620, "0 A ~100 KM/H", int(66 * k) + 1, AMARELO)
            rotulo(d, 600, 1170, "EM 1 CENTÉSIMO DE SEGUNDO", int(44 * k) + 1, (255, 255, 255))


def c_tamanho(d, img, t, T):
    selo(d)
    galho(d, 60, 1020, 1000)
    f = ease(min(1, max(0, t - 0.4) / 0.6))
    alvo = (980, 830)
    camaleao(d, 230, 1000, 0.75, T, lingua=f, alvo=alvo, cor=(150, 210, 90), cor2=(90, 150, 60))
    # régua: corpo x língua
    rotulo(d, 230, 1110, "CORPO", 40, (255, 255, 255))
    d.line([(110, 1070), (350, 1070)], fill=CIANO, width=6)
    if f > 0.95:
        d.line([(340, 720), (980, 720)], fill=AMARELO, width=6)
        for x in (340, 980):
            d.line([(x, 700), (x, 740)], fill=AMARELO, width=6)
        rotulo(d, 660, 660, "LÍNGUA: 2,5x O CORPO", 50, AMARELO)
    k = pop(min(1, max(0, t - 0.2) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1210, "CAMALEÃO MINÚSCULO", int(50 * k) + 1, (190, 255, 160))


def c_estilingue(d, img, t, T):
    # estilingue: forquilha + elástico esticando e soltando a "bolinha" da língua
    f = (T * 0.7) % 1
    puxa = ease(min(1, f / 0.6)) if f < 0.6 else 0.0
    x0, y0 = 360, 900
    d.line([(x0, y0 + 260), (x0, y0 + 60)], fill=GALHO, width=34)
    d.line([(x0, y0 + 60), (x0 - 90, y0 - 120)], fill=GALHO, width=30)
    d.line([(x0, y0 + 60), (x0 + 90, y0 - 120)], fill=GALHO, width=30)
    bx = x0 - 40 - puxa * 220
    by = y0 - 60 + puxa * 80
    if f < 0.6:
        d.line([(x0 - 90, y0 - 120), (bx, by), (x0 + 90, y0 - 120)], fill=LINGUA, width=12)
        d.ellipse([bx - 34, by - 34, bx + 34, by + 34], fill=LINGUA, outline=O, width=5)
        rotulo(d, 330, 640, "ENERGIA GUARDADA...", 48, (255, 255, 255))
    else:
        g = (f - 0.6) / 0.4
        d.line([(x0 - 90, y0 - 120), (x0 + 90, y0 - 120)], fill=LINGUA, width=12)
        px = x0 + 120 + g * 560
        d.ellipse([px - 34, y0 - 154, px + 34, y0 - 86], fill=LINGUA, outline=O, width=5)
        for k in range(3):
            d.line([(px - 80 - k * 50, y0 - 140 + k * 25), (px - 50 - k * 50, y0 - 140 + k * 25)],
                   fill=(255, 255, 255), width=5)
        rotulo(d, 700, 640, "SOLTA DE UMA VEZ!", 54, AMARELO)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1210, "LANÇADA FEITO ESTILINGUE", int(48 * k) + 1, (190, 255, 160))


def c_cta(d, img, t, T):
    g_lingua(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ESTILINGUE", titulo_y=400, desenho=g_lingua, fundo=(MATA1, MATA2),
         fala="Essa língua vai de zero a quase cem por hora num centésimo de segundo!"),
    dict(tipo="fato", titulo="CAMALEÃO", desenho=c_tamanho, fundo=((40, 110, 90), (8, 28, 22)),
         fala="É de um camaleão minúsculo, e estica duas vezes e meia o corpo."),
    dict(tipo="fato", titulo="O SEGREDO", desenho=c_estilingue, fundo=((110, 80, 40), (30, 20, 8)),
         fala="Ela guarda energia e dispara feito estilingue. Língua de atirador!"),
    dict(tipo="cta", titulo="ESTILINGUE", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520,
         desenho=c_cta, fundo=(MATA1, MATA2),
         fala="Segue a Maia: parte dois às seis, ainda mais louca! Porque essa língua..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "camaleao_p1.mp4"))
