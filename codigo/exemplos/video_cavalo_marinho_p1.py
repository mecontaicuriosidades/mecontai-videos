"""Cavalo-marinho, Parte 1 (BICHOS INSANOS #29). Formato v3 + ESTRATÉGIA DA SEMANA 14/12: "ADIVINHA" com 2 opções
desenhadas (A ou B) no 1º segundo, resposta em ~5–7 s, depois o fato + virada (loop). 15–20 s, selo visual sem fala.
Convite sem a palavra proibida.
Fatos: no cavalo-marinho é o MACHO que engravida — a fêmea deposita os ovos numa bolsa na barriga do macho, que os
fertiliza, carrega e dá à luz (NOAA Ocean Service "What is a seahorse?"; National Geographic "Seahorse Fathers Take
Reins in Childbirth"); num parto podem sair de poucas dezenas até cerca de 2 mil filhotes, conforme a espécie (vídeo
PADI/Mental Floss do macho dando à luz ~2.000 filhotes). Pinguim (opção A) é só a alternativa errada.
Os desenhos cavalo_marinho/pinguim/cartao/algas/selo/SERIE e as cores são importados pela P2."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "BICHOS INSANOS #29"
LAR = (250, 150, 60); LAR2 = (215, 100, 35); BARRIGA = (255, 205, 120)
MAR1 = (50, 175, 205); MAR2 = (6, 40, 76)
CARTAO = (255, 248, 232)
VERDE = (90, 220, 120); VERM = (240, 70, 70)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def algas(d, T, y=1260, cor=(60, 150, 80)):
    for i, x in enumerate((60, 180, 900, 1020)):
        pts = []
        for k in range(8):
            u = k / 7
            pts.append((x + math.sin(T * 1.6 + i + u * 3) * 22 * u, y - 260 * u))
        d.line(pts, fill=O, width=26)
        d.line(pts, fill=cor, width=16)


def cavalo_marinho(d, cx, cy, s, T, lado=1, bolsa=0.0, cor=LAR, cor2=LAR2):
    """Cavalo-marinho de perfil; (cx, cy) = meio do corpo; lado 1 = focinho pra direita.
    bolsa 0..1 = barriga do macho inchada (grávido). Retorna o centro da bolsa."""
    L = lado
    P = lambda x, y: (cx + x * s * L, cy + y * s)
    bob = math.sin(T * 2.2) * 6 * s
    sp = [(0, -150), (-12, -110), (-26, -60), (-28, -5), (-18, 48), (-2, 95), (8, 132), (4, 166), (-16, 190),
          (-38, 192), (-50, 172), (-44, 150), (-28, 146), (-20, 158)]
    rr = [30, 34, 40, 46, 48, 44, 34, 26, 20, 16, 13, 11, 9, 8]
    pts = [P(x, y + bob / s) for x, y in sp]
    w = max(3, int(6 * s))
    # nadadeira dorsal (abana)
    fx, fy = P(-52, 10 + bob / s)
    for k in range(6):
        a = math.radians(k * 14 - 30) + math.sin(T * 12 + k) * 0.15
        x2 = fx - math.cos(a) * 48 * s * L
        y2 = fy + math.sin(a) * 48 * s
        d.line([(fx, fy), (x2, y2)], fill=(255, 230, 190), width=max(3, int(7 * s)))
    # contorno e corpo
    for (x, y), r in zip(pts, rr):
        d.ellipse([x - (r + 4) * s, y - (r + 4) * s, x + (r + 4) * s, y + (r + 4) * s], fill=O)
    # bolsa por baixo do contorno da barriga
    bx, by = P(26 + 18 * bolsa, 60 + bob / s)
    br = (34 + 34 * bolsa) * s
    d.ellipse([bx - br - 4 * s, by - br * 0.9 - 4 * s, bx + br + 4 * s, by + br * 0.9 + 4 * s], fill=O)
    for (x, y), r in zip(pts, rr):
        d.ellipse([x - r * s, y - r * s, x + r * s, y + r * s], fill=cor)
    d.ellipse([bx - br, by - br * 0.9, bx + br, by + br * 0.9], fill=BARRIGA)
    # anéis do corpo
    for i in range(1, 9):
        (x, y), r = pts[i], rr[i]
        d.line([(x - r * 0.8 * s * L, y - 4 * s), (x + r * 0.3 * s * L, y + 6 * s)], fill=cor2, width=max(2, int(5 * s)))
    # cabeça + focinho
    hx, hy = P(14, -180 + bob / s)
    tip = P(105, -165 + bob / s)
    d.line([(hx, hy), tip], fill=O, width=int(34 * s))
    d.line([(hx, hy), tip], fill=cor, width=int(24 * s))
    d.ellipse([tip[0] - 15 * s, tip[1] - 15 * s, tip[0] + 15 * s, tip[1] + 15 * s], fill=cor, outline=O, width=w)
    d.ellipse([hx - 44 * s, hy - 38 * s, hx + 44 * s, hy + 38 * s], fill=cor, outline=O, width=w)
    # coroa
    for k in range(4):
        x = hx + (-30 + k * 14) * s * L
        d.polygon([(x - 8 * s, hy - 30 * s), (x + 8 * s, hy - 30 * s), (x + 2 * s * L, hy - 58 * s)], fill=cor2, outline=O)
    # olho
    ox, oy = hx + 12 * s * L, hy - 6 * s
    d.ellipse([ox - 15 * s, oy - 15 * s, ox + 15 * s, oy + 15 * s], fill=(255, 255, 255), outline=O, width=max(2, int(4 * s)))
    d.ellipse([ox - 5 * s + 4 * s * L, oy - 7 * s, ox + 9 * s * L if L == 1 else ox + 3 * s, oy + 7 * s], fill=O)
    return bx, by


def pinguim(d, cx, cy, s, T):
    w = max(3, int(6 * s))
    sway = math.sin(T * 3) * 4 * s
    for sx in (-1, 1):  # pés
        d.ellipse([cx + sx * 30 * s - 26 * s, cy + 150 * s, cx + sx * 30 * s + 26 * s, cy + 180 * s], fill=(250, 160, 40), outline=O, width=w)
    d.ellipse([cx - 95 * s + sway, cy - 170 * s, cx + 95 * s + sway, cy + 170 * s], fill=(30, 35, 50), outline=O, width=w)
    d.ellipse([cx - 66 * s + sway, cy - 95 * s, cx + 66 * s + sway, cy + 160 * s], fill=(250, 250, 250))
    for sx in (-1, 1):  # asas
        d.ellipse([cx + sx * 100 * s - 22 * s + sway, cy - 40 * s, cx + sx * 100 * s + 22 * s + sway, cy + 90 * s], fill=(30, 35, 50), outline=O, width=w)
        ex = cx + sx * 32 * s + sway
        d.ellipse([ex - 14 * s, cy - 115 * s, ex + 14 * s, cy - 87 * s], fill=(255, 255, 255), outline=O, width=max(2, int(3 * s)))
        d.ellipse([ex - 6 * s, cy - 108 * s, ex + 6 * s, cy - 94 * s], fill=O)
    d.polygon([(cx - 22 * s + sway, cy - 75 * s), (cx + 22 * s + sway, cy - 75 * s), (cx + sway, cy - 45 * s)], fill=(250, 160, 40), outline=O)


def cartao(d, cx, cy, letra, cor_letra=AMARELO, ok=None, k=1.0):
    d.rounded_rectangle([cx - 230, cy - 270, cx + 230, cy + 270], radius=40, fill=CARTAO, outline=O, width=8)
    d.ellipse([cx - 210, cy - 255, cx - 120, cy - 165], fill=(40, 60, 120), outline=O, width=6)
    rotulo(d, cx - 165, cy - 210, letra, 64, cor_letra, traduzir=False)
    if ok is not None and k > 0.05:
        if ok:
            d.rounded_rectangle([cx - 236, cy - 276, cx + 236, cy + 276], radius=44, outline=VERDE, width=int(14 * k) + 1)
        else:
            for a, b in (((-60, -60), (60, 60)), ((60, -60), (-60, 60))):
                d.line([(cx + a[0] * k, cy + a[1] * k), (cx + b[0] * k, cy + b[1] * k)], fill=O, width=34)
                d.line([(cx + a[0] * k, cy + a[1] * k), (cx + b[0] * k, cy + b[1] * k)], fill=VERM, width=22)


def g_adivinha(d, img, t, T, label=True, resposta=0.0):
    etiqueta(d)
    cartao(d, 285, 870, "A", ok=False if resposta else None, k=resposta)
    pinguim(d, 285, 880, 0.95, T)
    cartao(d, 795, 870, "B", ok=True if resposta else None, k=resposta)
    cavalo_marinho(d, 785, 905, 0.95, T, lado=1, bolsa=0.5 + 0.1 * math.sin(T * 3))
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 640, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_bolsa(d, img, t, T):
    selo(d)
    algas(d, T)
    g = ease(min(1, max(0, t - 0.4) / 1.4))
    bx, by = cavalo_marinho(d, 430, 910, 1.5, T, lado=1, bolsa=0.15 + 0.85 * g)
    # ovinhos entrando na bolsa
    for i in range(7):
        u = (T * 0.7 + i / 7) % 1
        x = 860 - u * (860 - bx) ; y = 700 + u * (by - 700) + math.sin(u * 6 + i) * 18
        if g < 0.98:
            d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(255, 220, 90), outline=O, width=4)
    k = pop(min(1, max(0, t - 0.2) / 0.4))
    if k > 0.05:
        rotulo(d, 800, 560, "FÊMEA: OS OVOS", int(42 * k) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 1.6) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 1225, "BOLSA NA BARRIGA DO PAI", int(46 * k2) + 1, AMARELO)


def c_parto(d, img, t, T):
    selo(d)
    algas(d, T, cor=(80, 130, 200))
    bx, by = cavalo_marinho(d, 330, 860, 1.25, T, lado=1, bolsa=0.7 + 0.08 * math.sin(T * 9))
    # nuvem de filhotes saindo da bolsa
    n = int(10 + 40 * ease(min(1, t / 2.5)))
    for i in range(n):
        a = i * 2.39996
        rad = 40 + (i * 13) % 330 + ((T * 40 + i * 7) % 60)
        x = bx + 60 + abs(math.cos(a)) * rad
        y = by + math.sin(a) * rad * 0.8 - 40
        if 0 < x < 1060 and 520 < y < 1180:
            cavalo_marinho(d, x, y, 0.13, T + i, lado=1, bolsa=0)
    k = pop(min(1, max(0, t - 0.5) / 0.5))
    if k > 0.05:
        rotulo(d, 760, 600, "ATÉ ~2 MIL FILHOTES", int(46 * k) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 2.4) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 1225, "PAI DE 2 MIL!", int(56 * k2) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="PAI GRÁVIDO", titulo_y=400, desenho=g_adivinha, fundo=(MAR1, MAR2),
         fala="Adivinha: em qual bicho o pai fica grávido? A ou B?"),
    dict(tipo="fato", titulo="É O B!", desenho=c_bolsa, fundo=((250, 140, 120), (80, 20, 30)),
         fala="É o B, o cavalo-marinho! A fêmea põe os ovos na bolsa do macho."),
    dict(tipo="fato", titulo="O PARTO", desenho=c_parto, fundo=((150, 120, 230), (24, 14, 70)),
         fala="E ele dá à luz até uns dois mil filhotes! Pai de dois mil!"),
    dict(tipo="cta", titulo="PAI GRÁVIDO", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520,
         desenho=c_cta, fundo=(MAR1, MAR2),
         fala="Segue a Maia: parte dois às seis, ainda mais louca! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "cavalo_marinho_p1.mp4"))
