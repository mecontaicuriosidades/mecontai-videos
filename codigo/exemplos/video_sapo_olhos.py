"""Sapo/rã: usa os OLHOS pra ENGOLIR (BICHOS INSANOS #47). Vídeo ÚNICO do dia (sem Parte 1/2), "ADIVINHA" A ou B.
A = coruja (pegadinha: olhão enorme, mas não engole com ele), B = rã (resposta certa).
Estratégia de 28/12: parte do corpo num lugar/uso absurdo (olho que ajuda a engolir; barriga que bebe água).
Fatos: ao engolir, a rã afunda os olhos pra dentro da cabeça; o fundo do olho empurra a comida pra garganta
(Levine, Lopez & Carpenter, Journal of Experimental Biology 2004, rã-leopardo Rana pipiens, filmado com raio X;
sem esse movimento ela precisou de mais engolidas por grilo, de 2,3 para 4,0 — via Discover Magazine e Mental Floss).
Rãs e sapos quase não bebem pela boca: absorvem água pela pele, principalmente por uma área da barriga
e das coxas ("pelvic patch") — Live Science "How do frogs breathe and drink through their skin?"; PubMed 15702461."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_cavalo_marinho_p1 import cartao
from video_rena import coruja

SERIE = "BICHOS INSANOS #47"
F1 = (240, 120, 60); F2 = (110, 30, 30)
RA = (110, 200, 80); RA2 = (60, 140, 50); BARRIGA = (230, 240, 170); OLHO = (255, 200, 40)
BOCA = (200, 70, 90); GRILO = (120, 80, 40); AGUA = (120, 200, 255); AGUA2 = (40, 120, 220)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def engole_fase(T, per=1.8):
    """0..1..0: os olhos afundam e voltam uma vez a cada 'per' segundos."""
    u = (T % per) / per
    return math.sin(min(1, u / .45) * math.pi) if u < .45 else 0.0


def ra(d, cx, cy, s, T, afunda=0.0, boca=0.0, pisca=True):
    """Rã sentada, de frente; (cx, cy) = centro do corpo. afunda (0..1) = olhos descendo pra dentro da cabeça.
    Devolve (x, y) dos dois olhos."""
    w = max(4, int(7 * s))
    # patas de trás dobradas
    for k in (-1, 1):
        el(d, cx + k * 120 * s, cy + 70 * s, 80 * s, 55 * s, RA2, w)
        d.polygon([(cx + k * 150 * s, cy + 115 * s), (cx + k * 230 * s, cy + 130 * s), (cx + k * 140 * s, cy + 135 * s)],
                  fill=RA2, outline=O)
    # corpo
    el(d, cx, cy, 150 * s, 120 * s, RA, w)
    el(d, cx, cy + 35 * s, 95 * s, 70 * s, BARRIGA, 0)
    # patas da frente
    for k in (-1, 1):
        d.line([(cx + k * 60 * s, cy + 40 * s), (cx + k * 75 * s, cy + 125 * s)], fill=O, width=int(34 * s))
        d.line([(cx + k * 60 * s, cy + 40 * s), (cx + k * 75 * s, cy + 125 * s)], fill=RA, width=int(22 * s))
    # cabeça larga
    hy = cy - 95 * s
    el(d, cx, hy, 135 * s, 70 * s, RA, w)
    # olhos no alto (afundam)
    olhos = []
    for k in (-1, 1):
        ex, ey = cx + k * 72 * s, hy - (60 - 45 * afunda) * s
        el(d, ex, ey, 40 * s, 40 * s, RA, w)
        if pisca and T % 3.1 < .12 or afunda > .6:
            d.line([(ex - 28 * s, ey), (ex + 28 * s, ey)], fill=O, width=w)
        else:
            el(d, ex, ey, 27 * s, 27 * s, OLHO, max(3, w - 3))
            d.rectangle([ex - 16 * s, ey - 5 * s, ex + 16 * s, ey + 5 * s], fill=O)
        olhos.append((ex, ey))
    # boca
    if boca > .05:
        d.chord([cx - 95 * s, hy - 10 * s, cx + 95 * s, hy + (20 + 60 * boca) * s], 0, 180, fill=BOCA, outline=O, width=w)
    else:
        d.arc([cx - 95 * s, hy - 40 * s, cx + 95 * s, hy + 30 * s], 20, 160, fill=O, width=w)
    return olhos


def grilo(d, x, y, s):
    el(d, x, y, 34 * s, 16 * s, GRILO, max(3, int(5 * s)))
    el(d, x + 30 * s, y - 4 * s, 13 * s, 13 * s, GRILO, max(3, int(5 * s)))
    d.line([(x + 40 * s, y - 12 * s), (x + 80 * s, y - 40 * s)], fill=O, width=max(2, int(4 * s)))
    d.line([(x - 10 * s, y), (x - 40 * s, y - 30 * s), (x - 55 * s, y + 10 * s)], fill=O, width=max(3, int(6 * s)))


def g_adivinha(d, img, t, T, label=True, resposta=0.0):
    etiqueta(d)
    cartao(d, 285, 870, "A", ok=False if resposta else None, k=resposta)
    coruja(d, 285, 910, .78, T)
    cartao(d, 795, 870, "B", ok=True if resposta else None, k=resposta)
    ra(d, 795, 960, .95, T, afunda=engole_fase(T, 2.2))
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 540, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def corte(d, cx, cy, s, afunda):
    """Corte de lado da cabeça da rã: o olho desce e empurra a comida (bolinha) pra garganta."""
    w = max(4, int(7 * s))
    d.rounded_rectangle([cx - 230 * s, cy - 150 * s, cx + 230 * s, cy + 150 * s], radius=int(110 * s), fill=RA, outline=O, width=w)
    # céu da boca / garganta
    d.rounded_rectangle([cx - 190 * s, cy + 10 * s, cx + 250 * s, cy + 90 * s], radius=int(35 * s), fill=BOCA, outline=O, width=w)
    # comida: anda pra direita (garganta) quando o olho desce
    fx = cx + (-60 + 170 * afunda) * s
    el(d, fx, cy + 50 * s, 34 * s, 30 * s, GRILO, w)
    # olho descendo
    ey = cy - (80 - 95 * afunda) * s
    el(d, cx - 60 * s, ey, 62 * s, 62 * s, (250, 250, 250), w)
    el(d, cx - 60 * s, ey - 10 * s, 30 * s, 30 * s, OLHO, max(3, w - 3))
    rotulo(d, cx + 250 * s, cy + 150 * s, "GARGANTA", int(36 * s), (255, 255, 255))
    return (cx - 60 * s, ey), (fx, cy + 50 * s)


def c_resposta(d, img, t, T):
    selo(d)
    if t < 2.2:
        af = 0.0; boca = 0.0
        # grilo chegando e a língua pega
        gx = 880 - 200 * ease(min(1, t / 1.4))
        if t < 1.5:
            grilo(d, gx, 700, 1.0)
        else:
            boca = .6
        olhos = ra(d, 540, 960, 1.35, T, afunda=af, boca=boca, pisca=False)
    else:
        af = engole_fase(T, 1.6)
        olhos = ra(d, 540, 960, 1.35, T, afunda=af, pisca=False)
    k = pop(min(1, max(0, t - .2) / .4))
    if k > .05: rotulo(d, 540, 540, "A RÃ!", int(66 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 2.4) / .4))
    if k > .05:
        for (ex, ey) in olhos:
            seta(d, ex + (150 if ex > 540 else -150), ey - 110, ex, ey - 30, AMARELO, 12)
        rotulo(d, 540, 1225, "OS OLHOS AFUNDAM!", int(54 * k) + 1, AMARELO)


def c_raiox(d, img, t, T):
    selo(d)
    af = engole_fase(T, 1.9) if t > .6 else 0.0
    (ox, oy), (fx, fy) = corte(d, 540, 860, 1.0, af)
    k1 = pop(min(1, max(0, t - .2) / .4))
    if k1 > .05: rotulo(d, 540, 540, "VISTO POR DENTRO", int(56 * k1) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 1.4) / .4))
    if k2 > .05:
        seta(d, 200, 700, ox - 50, oy - 20, AMARELO, 12)
        rotulo(d, 200, 650, "OLHO", int(48 * k2) + 1, AMARELO)
    k3 = pop(min(1, max(0, t - 2.8) / .4))
    if k3 > .05: rotulo(d, 540, 1130, "EMPURRA A COMIDA!", int(54 * k3) + 1, AMARELO)


def c_pele(d, img, t, T):
    selo(d)
    # poça e rã sentada nela; gotas sobem pela barriga
    d.ellipse([140, 1060, 940, 1200], fill=AGUA2, outline=O, width=7)
    d.ellipse([200, 1075, 880, 1170], fill=AGUA, outline=None)
    ra(d, 540, 960, 1.05, T)
    k = min(1, max(0, t - .8) / 1.0)
    if k > .05:
        for i in range(8):
            u = (T * .7 + i / 8) % 1
            x = 450 + (i % 4) * 60
            y = 1090 - u * 140
            el(d, x, y, 12 * k, 16 * k, AGUA, 3)
    k1 = pop(min(1, max(0, t - .2) / .4))
    if k1 > .05: rotulo(d, 540, 540, "NÃO BEBE PELA BOCA", int(52 * k1) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 2.0) / .4))
    if k2 > .05:
        seta(d, 820, 760, 640, 1010, AMARELO, 12)
        rotulo(d, 790, 700, "PELA BARRIGA!", int(50 * k2) + 1, AGUA)
    k3 = pop(min(1, max(0, t - 3.8) / .4))
    if k3 > .05: rotulo(d, 540, 1250, "CANUDO EMBUTIDO!", int(52 * k3) + 1, AMARELO)


def c_cta(d, img, t, T): g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ENGOLE?!", titulo_y=400, desenho=g_adivinha, fundo=(F1, F2),
         fala="Adivinha: qual desses bichos usa os olhos pra engolir? A ou B?"),
    dict(tipo="fato", titulo="É O B!", desenho=c_resposta, fundo=((210, 245, 255), (60, 150, 200)),
         fala="É o B! A rã! Na hora de engolir, os olhos dela afundam pra dentro da cabeça!"),
    dict(tipo="fato", titulo="POR DENTRO", desenho=c_raiox, fundo=((40, 40, 60), (10, 10, 25)),
         fala="Filmaram com raio X: o olho desce e empurra a comida pra garganta!"),
    dict(tipo="fato", titulo="E A ÁGUA?", desenho=c_pele, fundo=((230, 255, 210), (90, 170, 80)),
         fala="E ela quase não bebe pela boca: a água entra pela pele da barriga. Canudo embutido!"),
    dict(tipo="cta", titulo="ENGOLE?!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "sapo_olhos.mp4"))
