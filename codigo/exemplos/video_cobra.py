"""Cobra: sente o CHEIRO com a LÍNGUA (BICHOS INSANOS #46). Vídeo ÚNICO do dia (sem Parte 1/2), "ADIVINHA" A ou B.
A = cobra (resposta certa), B = tamanduá (pegadinha: língua enorme, mas usa pra comer formiga).
Estratégia de 28/12: parte do corpo num lugar/uso absurdo (nariz na língua).
Fatos: a cobra põe a língua pra fora, recolhe partículas de cheiro do ar e do chão e leva pra um órgão no céu da boca,
o órgão vomeronasal (órgão de Jacobson); a ponta bifurcada deixa cada lado pegar cheiro de um lado, e a cobra compara
os dois: "cheiro em estéreo", útil pra seguir trilhas (Kurt Schwenk, University of Connecticut — UConn Today 2021
"Smelling in Stereo: The Real Reason Snakes Have Flicking, Forked Tongues"; The Conversation "Explainer: why do
snakes flick their tongues?"; Wikipedia "Forked tongue")."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_cavalo_marinho_p1 import cartao

SERIE = "BICHOS INSANOS #46"
F1 = (90, 170, 60); F2 = (20, 70, 30)
VERDE = (120, 200, 70); VERDE2 = (70, 140, 40); BARRIGA = (230, 230, 140); LINGUA = (230, 40, 60)
TAMAN = (150, 120, 90); TAMAN2 = (90, 70, 55); CHEIRO = (255, 180, 230); CHEIRO2 = (170, 230, 255)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def lingua_bifurcada(d, x, y, ang, L, s, abre=1.0):
    """Língua vermelha que sai em (x, y) na direção ang (rad), comprimento L, com a ponta em forquilha.
    Devolve as 2 pontas."""
    if L < 4: return []
    mx, my = x + math.cos(ang) * L * .7, y + math.sin(ang) * L * .7
    d.line([(x, y), (mx, my)], fill=O, width=int(16 * s) + 2)
    d.line([(x, y), (mx, my)], fill=LINGUA, width=int(9 * s) + 1)
    pontas = []
    for k in (-1, 1):
        a = ang + k * .45 * abre
        px, py = mx + math.cos(a) * L * .35, my + math.sin(a) * L * .35
        d.line([(mx, my), (px, py)], fill=O, width=int(14 * s) + 2)
        d.line([(mx, my), (px, py)], fill=LINGUA, width=int(7 * s) + 1)
        pontas.append((px, py))
    return pontas


def cobra(d, cx, cy, s, T, lingua=1.0, lado=1, ondula=1.0):
    """Cobra de lado, rastejando; (cx, cy) = meio do corpo. lingua (0..1) = quanto a língua está pra fora.
    Devolve ((hx, hy), pontas da língua)."""
    N = 40
    pts = []
    for i in range(N):
        u = i / (N - 1)
        x = cx + lado * (-300 + 560 * u) * s
        y = cy + math.sin(u * 3 * math.pi + T * 2.2 * ondula) * 45 * s * (1 - .7 * u)
        pts.append((x, y))
    d.line(pts, fill=O, width=int(74 * s), joint="curve")
    d.line(pts, fill=VERDE, width=int(58 * s), joint="curve")
    # manchas no dorso
    for i in range(4, N - 4, 5):
        x, y = pts[i]
        el(d, x, y - 4 * s, 14 * s, 10 * s, VERDE2, 0)
    # rabo afinando
    tx, ty = pts[0]
    d.polygon([(tx, ty - 26 * s), (tx, ty + 26 * s), (tx - lado * 60 * s, ty + 10 * s)], fill=VERDE, outline=O)
    hx, hy = pts[-1][0] + lado * 30 * s, pts[-1][1] - 10 * s
    el(d, hx, hy, 66 * s, 46 * s, VERDE, max(4, int(7 * s)))
    el(d, hx - lado * 8 * s, hy + 18 * s, 50 * s, 16 * s, BARRIGA, 0)
    # olho
    el(d, hx + lado * 14 * s, hy - 16 * s, 14 * s, 14 * s, (255, 230, 80), max(3, int(4 * s)))
    d.rectangle([hx + lado * 14 * s - 3 * s, hy - 27 * s, hx + lado * 14 * s + 3 * s, hy - 5 * s], fill=O)
    # narina
    el(d, hx + lado * 50 * s, hy - 12 * s, 5 * s, 4 * s, O, 0)
    pontas = lingua_bifurcada(d, hx + lado * 62 * s, hy + 8 * s, 0 if lado > 0 else math.pi, 120 * s * lingua, s)
    return (hx, hy), pontas


def tamandua(d, cx, cy, s, T):
    """Tamanduá de lado com o focinho comprido e a língua fininha pra fora; (cx, cy) = centro do corpo."""
    w = max(4, int(7 * s))
    # rabo peludo
    d.polygon([(cx + 90 * s, cy - 40 * s), (cx + 230 * s, cy - 170 * s), (cx + 250 * s, cy - 60 * s), (cx + 120 * s, cy + 30 * s)],
              fill=TAMAN2, outline=O)
    # pernas
    for dx in (-80, 70):
        d.rounded_rectangle([cx + (dx - 20) * s, cy + 40 * s, cx + (dx + 20) * s, cy + 140 * s], radius=int(12 * s), fill=TAMAN2, outline=O, width=w)
    el(d, cx, cy, 140 * s, 80 * s, TAMAN, w)
    # faixa preta e branca
    d.polygon([(cx - 120 * s, cy - 40 * s), (cx + 20 * s, cy + 10 * s), (cx + 10 * s, cy + 40 * s), (cx - 120 * s, cy - 5 * s)], fill=O)
    d.polygon([(cx - 120 * s, cy - 60 * s), (cx + 30 * s, cy - 10 * s), (cx + 20 * s, cy + 10 * s), (cx - 120 * s, cy - 40 * s)], fill=(245, 245, 235))
    # cabeça e focinho comprido (pra esquerda)
    el(d, cx - 150 * s, cy - 45 * s, 50 * s, 38 * s, TAMAN, w)
    d.polygon([(cx - 180 * s, cy - 70 * s), (cx - 330 * s, cy - 10 * s), (cx - 325 * s, cy + 5 * s), (cx - 180 * s, cy - 20 * s)], fill=TAMAN, outline=O)
    el(d, cx - 150 * s, cy - 58 * s, 7 * s, 7 * s, O, 0)
    # língua fininha mexendo
    L = (60 + 40 * (.5 + .5 * math.sin(T * 6))) * s
    d.line([(cx - 325 * s, cy), (cx - 325 * s - L, cy + 14 * s)], fill=O, width=int(9 * s) + 2)
    d.line([(cx - 325 * s, cy), (cx - 325 * s - L, cy + 14 * s)], fill=(255, 140, 170), width=int(5 * s) + 1)


def lingua_pisca(T, per=1.3):
    u = (T % per) / per
    return math.sin(min(1, u / .55) * math.pi) if u < .55 else 0.0


def g_adivinha(d, img, t, T, label=True, resposta=0.0):
    etiqueta(d)
    cartao(d, 285, 870, "A", ok=True if resposta else None, k=resposta)
    cobra(d, 300, 900, .56, T, lingua=lingua_pisca(T))
    cartao(d, 795, 870, "B", ok=False if resposta else None, k=resposta)
    tamandua(d, 830, 900, .62, T)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 540, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_resposta(d, img, t, T):
    selo(d)
    lig = lingua_pisca(T, 1.6) if t > .6 else 0.0
    (hx, hy), pontas = cobra(d, 470, 920, 1.05, T, lingua=lig)
    # cheirinhos flutuando no ar, perto da língua
    for i in range(9):
        a = T * .8 + i * 2.1
        x = 860 + math.cos(a) * (60 + 15 * i % 70)
        y = 900 + math.sin(a * 1.3) * 120
        el(d, x, y, 12, 12, CHEIRO if i % 2 else CHEIRO2, 3)
    k = pop(min(1, max(0, t - .2) / .4))
    if k > .05: rotulo(d, 540, 540, "A COBRA!", int(66 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 1.6) / .4))
    if k > .05: rotulo(d, 800, 700, "PEGA O CHEIRO DO AR", int(42 * k) + 1, CHEIRO)
    k = pop(min(1, max(0, t - 3.6) / .4))
    if k > .05:
        seta(d, 560, 1160, hx + 20, hy + 20, AMARELO, 12)
        rotulo(d, 540, 1220, "E LEVA PRO CÉU DA BOCA", int(44 * k) + 1, AMARELO)


def cabeca_frente(d, cx, cy, s, T, k):
    """Cabeça de cobra vista de frente, com a língua em forquilha descendo; k (0..1) mostra o cheiro de cada lado."""
    w = max(4, int(7 * s))
    el(d, cx, cy, 190 * s, 150 * s, VERDE, w)
    el(d, cx, cy + 60 * s, 130 * s, 60 * s, BARRIGA, 0)
    for j in (-1, 1):
        el(d, cx + j * 110 * s, cy - 50 * s, 34 * s, 34 * s, (255, 230, 80), max(3, w - 2))
        d.rectangle([cx + j * 110 * s - 6 * s, cy - 78 * s, cx + j * 110 * s + 6 * s, cy - 22 * s], fill=O)
        el(d, cx + j * 30 * s, cy + 10 * s, 9 * s, 6 * s, O, 0)
    L = 230 * s * (.75 + .25 * math.sin(T * 6))
    pontas = lingua_bifurcada(d, cx, cy + 120 * s, math.pi / 2, L, s * 1.4, abre=1.6)
    if k > .05 and pontas:
        for j, (px, py) in enumerate(pontas):
            cor = CHEIRO if j == 0 else CHEIRO2
            for i in range(5):
                a = T * 1.5 + i * 1.25
                el(d, px + (j * 2 - 1) * (50 + 30 * i) * k, py - 20 + math.sin(a) * 50, 18 * k, 18 * k, cor, 3)
    return pontas


def c_estereo(d, img, t, T):
    selo(d)
    k = min(1, max(0, t - 1.0) / 1.2)
    pontas = cabeca_frente(d, 540, 720, .95, T, k)
    k1 = pop(min(1, max(0, t - .2) / .4))
    if k1 > .05: rotulo(d, 540, 520, "PONTA DUPLA!", int(60 * k1) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 1.6) / .4))
    if k2 > .05 and pontas:
        rotulo(d, 230, 1050, "ESQUERDA", int(46 * k2) + 1, CHEIRO)
        rotulo(d, 850, 1050, "DIREITA", int(46 * k2) + 1, CHEIRO2)
    k3 = pop(min(1, max(0, t - 3.0) / .4))
    if k3 > .05: rotulo(d, 540, 1130, "CHEIRO EM ESTÉREO!", int(52 * k3) + 1, AMARELO)
    k4 = pop(min(1, max(0, t - 4.6) / .4))
    if k4 > .05: rotulo(d, 540, 1205, "GPS DE CHEIRO!", int(50 * k4) + 1, AMARELO)


def c_cta(d, img, t, T): g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="NA LÍNGUA!", titulo_y=400, desenho=g_adivinha, fundo=(F1, F2),
         fala="Adivinha: qual desses bichos sente o cheiro com a língua? A ou B?"),
    dict(tipo="fato", titulo="É O A!", desenho=c_resposta, fundo=((255, 240, 190), (220, 150, 60)),
         fala="É o A! A cobra! Cada vez que a língua sai, ela pega cheirinhos do ar, e leva pra um órgão no céu da boca!"),
    dict(tipo="fato", titulo="EM ESTÉREO", desenho=c_estereo, fundo=((60, 40, 120), (15, 10, 50)),
         fala="E a ponta é dupla por um motivo: cada lado cheira um lado, e ela compara os dois. É cheiro em estéreo! GPS de cheiro!"),
    dict(tipo="cta", titulo="NA LÍNGUA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "cobra.mp4"))
