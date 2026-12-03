"""Vombate, Parte 1 (BICHOS INSANOS #18). Formato v3 + ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, selo visual sem fala, 1 frase de opinião da MAIA). Convite sem a palavra proibida.
Fatos (Yang et al., Soft Matter 2021; Univ. of Tasmania / Georgia Tech; Ig Nobel de Física 2019): o vombate
(wombat), marsupial da Austrália, faz cocô em formato de cubo, cerca de 80 a 100 cubinhos por noite; o formato
é dado na parte final do intestino, que tem trechos mais duros e mais moles na parede, moldando as quinas;
a pesquisa ganhou o Ig Nobel de Física em 2019."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, contador, O
import idioma

SERIE = "BICHOS INSANOS #18"
MATO1 = (70, 110, 60); MATO2 = (18, 30, 14)
PELO = (150, 115, 80); PELO2 = (110, 82, 55); NARIZ = (50, 40, 35)
COCO = (110, 70, 40); COCO2 = (80, 50, 28)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def vombate(d, cx, cy, s, T, lado=1, olho_fechado=False, anda=True):
    """Vombate de lado, corpo redondo tipo barril. lado=1 cabeça à direita."""
    passo = math.sin(T * 8) * 12 * s if anda else 0
    # pernas
    for k, dx in enumerate((-150, -70, 90, 160)):
        px = cx + lado * dx * s + (passo if k % 2 else -passo)
        d.rounded_rectangle([px - 30 * s, cy + 70 * s, px + 30 * s, cy + 175 * s], radius=int(14 * s), fill=PELO2,
                            outline=O, width=5)
    # corpo
    d.ellipse([cx - 240 * s, cy - 150 * s, cx + 220 * s, cy + 150 * s], fill=PELO, outline=O, width=6)
    d.chord([cx - 220 * s, cy + 20 * s, cx + 200 * s, cy + 140 * s], 0, 180, fill=PELO2)
    # cabeça
    hx, hy = cx + lado * 210 * s, cy - 20 * s
    d.ellipse([hx - 120 * s, hy - 105 * s, hx + 120 * s, hy + 100 * s], fill=PELO, outline=O, width=6)
    # orelhas
    for dx in (-60, 10):
        ox = hx + lado * dx * s
        d.polygon([(ox - 28 * s, hy - 80 * s), (ox + 2 * s, hy - 150 * s), (ox + 30 * s, hy - 82 * s)], fill=PELO2,
                  outline=O)
    # focinho e nariz
    nx = hx + lado * 95 * s
    d.ellipse([nx - 50 * s, hy - 25 * s, nx + 50 * s, hy + 45 * s], fill=NARIZ, outline=O, width=4)
    d.ellipse([nx - 20 * s, hy - 5 * s, nx - 6 * s, hy + 9 * s], fill=O)
    d.ellipse([nx + 6 * s, hy - 5 * s, nx + 20 * s, hy + 9 * s], fill=O)
    # olho
    ex, ey = hx + lado * 30 * s, hy - 35 * s
    if olho_fechado:
        d.arc([ex - 16 * s, ey - 10 * s, ex + 16 * s, ey + 14 * s], 10, 170, fill=O, width=5)
    else:
        d.ellipse([ex - 15 * s, ey - 15 * s, ex + 15 * s, ey + 15 * s], fill=O)
        d.ellipse([ex - 3 * s, ey - 11 * s, ex + 6 * s, ey - 2 * s], fill=(255, 255, 255))
    # bochecha
    d.ellipse([hx - 10 * s, hy + 20 * s, hx + 40 * s, hy + 50 * s], fill=(205, 140, 120))


def cubo(d, x, y, l, rot=0.0):
    """Cubinho de cocô em perspectiva simples."""
    p = l * 0.35
    d.polygon([(x, y), (x + l, y), (x + l, y + l), (x, y + l)], fill=COCO, outline=O)
    d.polygon([(x, y), (x + p, y - p), (x + l + p, y - p), (x + l, y)], fill=(140, 95, 60), outline=O)
    d.polygon([(x + l, y), (x + l + p, y - p), (x + l + p, y + l - p), (x + l, y + l)], fill=COCO2, outline=O)


def chao(d, y=1080):
    d.rectangle([0, y, 1080, 1300], fill=(95, 75, 45))
    for i in range(14):
        x = i * 80 + 20
        d.line([(x, y), (x - 10, y - 30)], fill=(90, 150, 70), width=6)
        d.line([(x + 15, y), (x + 25, y - 26)], fill=(90, 150, 70), width=6)


def g_cubos(d, img, t, T, label=True):
    etiqueta(d)
    chao(d)
    vombate(d, 600, 840, 0.95, T, lado=1)
    # cubinhos saindo de trás, em fila
    n = 1 + int(min(5, t * 3)) if label else 5
    for i in range(n):
        cubo(d, 330 - i * 95, 1000 + (i % 2) * 8, 62)
    if label:
        k = pop(min(1, max(0, t - 0.5) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1170, "COCÔ EM CUBO!", int(64 * k) + 1, AMARELO)


def c_noite(d, img, t, T):
    selo(d)
    # lua
    d.ellipse([820, 520, 940, 640], fill=(250, 240, 200), outline=O, width=4)
    d.ellipse([850, 515, 960, 625], fill=(20, 26, 50))
    chao(d, 1100)
    vombate(d, 360, 860, 0.7, T, lado=1)
    # pilha de cubos que cresce
    alvo = int(ease(min(1, t / 1.8)) * 12)
    pos = [(620, 1040), (690, 1040), (760, 1040), (830, 1040), (655, 980), (725, 980), (795, 980), (690, 920),
           (760, 920), (725, 860), (900, 1040), (865, 980)]
    for i in range(alvo):
        x, y = pos[i]
        cubo(d, x, y, 55)
    contador(d, 540, 1180, 100, t, dur=1.6, tam=96, sufixo=" POR NOITE")
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 300, 600, "AUSTRÁLIA", int(52 * k) + 1, (150, 255, 170))


def c_intestino(d, img, t, T):
    # tubo do intestino visto em corte, com faixas duras e moles que apertam as quinas
    y0, y1 = 700, 980
    d.rounded_rectangle([60, y0, 1020, y1], radius=120, fill=(235, 150, 160), outline=O, width=7)
    d.rounded_rectangle([120, y0 + 60, 960, y1 - 60], radius=80, fill=(150, 70, 80), outline=O, width=5)
    for i in range(6):
        x = 160 + i * 140
        dura = i % 2 == 0
        cor = (255, 200, 90) if dura else (255, 170, 190)
        d.rectangle([x, y0 + 8, x + 60, y0 + 54], fill=cor, outline=O, width=3)
        d.rectangle([x, y1 - 54, x + 60, y1 - 8], fill=cor, outline=O, width=3)
    # massa andando e ficando quadrada
    f = (T * 0.25) % 1
    x = 160 + f * 700
    lado = 110
    quad = f  # vai ficando quadrada
    r = int(55 * (1 - quad))
    d.rounded_rectangle([x, 840 - lado / 2, x + lado, 840 + lado / 2], radius=max(4, r), fill=COCO, outline=O, width=4)
    seta(d, 120, 1060, 960, 1060, cor=(255, 255, 255))
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 300, 620, "PARTE DURA", int(46 * k) + 1, (255, 200, 90))
        rotulo(d, 780, 620, "PARTE MOLE", int(46 * k) + 1, (255, 170, 190))
        rotulo(d, 540, 1140, "O INTESTINO MOLDA AS QUINAS", int(42 * k) + 1, AMARELO)
        rotulo(d, 540, 1220, "IG NOBEL 2019", int(44 * k) + 1, CIANO, traduzir=False)


def c_cta(d, img, t, T):
    g_cubos(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="CUBOS!", titulo_y=400, desenho=g_cubos, fundo=(MATO1, MATO2),
         fala="Esse bicho faz cocô em formato de cubo!"),
    dict(tipo="fato", titulo="VOMBATE", desenho=c_noite, fundo=((30, 40, 80), (8, 10, 24)),
         fala="É o vombate, da Austrália. Ele solta até uns cem cubinhos por noite."),
    dict(tipo="fato", titulo="O SEGREDO", desenho=c_intestino, fundo=((110, 50, 70), (28, 10, 18)),
         fala="Quem faz as quinas é o intestino, com partes duras e partes moles. Fábrica de dadinho!"),
    dict(tipo="cta", titulo="CUBOS!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520, desenho=c_cta,
         fundo=(MATO1, MATO2),
         fala="Segue a Maia pra parte dois às seis, ainda mais louca! Porque esse bicho..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "vombate_p1.mp4"))
