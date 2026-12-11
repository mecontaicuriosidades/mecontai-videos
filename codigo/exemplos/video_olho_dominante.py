"""Faz o teste: aponta o polegar para alguma coisa longe e fecha um olho de cada vez — com um olho o dedo "pula", com o
outro fica parado: esse é o seu olho dominante (CIÊNCIA BIZARRA #33). Formato v3 + ESTRATÉGIA DA SEMANA 07/12: avulso
"FAZ O TESTE" (testável agora, sentado, em 5 s, sem risco), instrução no 1º segundo, 15–20 s, opinião da MAIA, loop.
Fatos (American Academy of Ophthalmology "Eye Dominance"; Cleveland Clinic "Dominant Eye"; All About Vision "Dominant eye
test"; Wikipedia "Ocular dominance"): o teste do polegar/apontar (tipo Miles/Porta) mostra o olho dominante — o olho cuja
imagem o cérebro prefere; quando ele fica aberto o polegar continua alinhado, quando ele fecha o polegar parece pular;
cerca de dois terços das pessoas têm o olho direito dominante. Curiosidade, sem conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #33"
MOST1 = (215, 165, 45); MOST2 = (55, 32, 6)
PELE = (240, 195, 160); PELE2 = (205, 150, 115); CABELO = (70, 45, 30)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def relogio(d, cx, cy, r, T):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 250, 245), outline=O, width=8)
    for i in range(12):
        a = i * math.pi / 6
        d.line([(cx + math.cos(a) * r * 0.8, cy + math.sin(a) * r * 0.8), (cx + math.cos(a) * r * 0.92, cy + math.sin(a) * r * 0.92)], fill=O, width=5)
    a = T * 1.5
    d.line([(cx, cy), (cx + math.cos(a) * r * 0.7, cy + math.sin(a) * r * 0.7)], fill=(220, 50, 50), width=7)
    d.line([(cx, cy), (cx, cy - r * 0.5)], fill=O, width=9)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=O)


def polegar(d, x, y, s):
    """Punho fechado com o polegar pra cima; (x, y) = ponta do polegar."""
    d.rounded_rectangle([x - 45 * s, y, x + 45 * s, y + 200 * s], radius=int(45 * s), fill=PELE, outline=O, width=8)
    d.arc([x - 25 * s, y + 15 * s, x + 25 * s, y + 70 * s], 200, 340, fill=PELE2, width=5)
    d.rounded_rectangle([x - 120 * s, y + 150 * s, x + 70 * s, y + 380 * s], radius=int(60 * s), fill=PELE, outline=O, width=8)
    for k in range(3):
        yy = y + (190 + k * 55) * s
        d.arc([x - 110 * s, yy, x - 40 * s, yy + 50 * s], 90, 270, fill=PELE2, width=5)
    d.rounded_rectangle([x - 90 * s, y + 360 * s, x + 50 * s, y + 560 * s], radius=int(30 * s), fill=PELE, outline=O, width=8)


def olho(d, cx, cy, r, aberto=True, coroa=False, T=0):
    if aberto:
        d.ellipse([cx - r, cy - r * 0.6, cx + r, cy + r * 0.6], fill=(255, 255, 255), outline=O, width=7)
        d.ellipse([cx - r * 0.4, cy - r * 0.4, cx + r * 0.4, cy + r * 0.4], fill=(110, 70, 40), outline=O, width=4)
        d.ellipse([cx - r * 0.18, cy - r * 0.18, cx + r * 0.18, cy + r * 0.18], fill=O)
        d.ellipse([cx - r * 0.3, cy - r * 0.32, cx - r * 0.12, cy - r * 0.14], fill=(255, 255, 255))
    else:
        d.arc([cx - r, cy - r * 0.5, cx + r, cy + r * 0.5], 10, 170, fill=O, width=9)
    if coroa:
        b = cy - r * 0.75
        pts = [(cx - r * 0.6, b), (cx - r * 0.6, b - r * 0.5), (cx - r * 0.3, b - r * 0.25), (cx, b - r * 0.6),
               (cx + r * 0.3, b - r * 0.25), (cx + r * 0.6, b - r * 0.5), (cx + r * 0.6, b)]
        d.polygon(pts, fill=AMARELO, outline=O)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    relogio(d, 540, 640, 110, T)
    # polegar em primeiro plano, alinhado com o relógio
    polegar(d, 540, 700, 0.9)
    # par de olhos piscando alternado (canto)
    fase = int(T * 1.5) % 2
    olho(d, 190, 1000, 70, aberto=fase == 0)
    olho(d, 890, 1000, 70, aberto=fase == 1)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1235, "MIRA E FECHA UM OLHO", int(54 * k) + 1, AMARELO)


def c_pulou(d, img, t, T):
    selo(d)
    # dois quadros: com cada olho aberto
    for i, (x, desloc, txt, cor) in enumerate(((290, 0, "PARADO", (170, 240, 140)), (790, 1, "PULOU!", (255, 140, 120)))):
        k = pop(min(1, max(0, t - 0.2 - i * 0.6) / 0.5))
        if k < 0.05:
            continue
        d.rounded_rectangle([x - 220, 520, x + 220, 1040], radius=30, fill=(40, 60, 90), outline=O, width=7)
        relogio(d, x, 640, 70, T)
        px = x + (110 if desloc else 0)
        polegar(d, px, 720, 0.55)
        if desloc:
            seta(d, x + 10, 690, px - 40, 690, cor=AMARELO, w=10)
        rotulo(d, x, 1090, txt, 52, cor)
    k = pop(min(1, max(0, t - 1.6) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1170, "UM OLHO MANDA MAIS", int(56 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1240, "O QUE FICA PARADO", int(48 * k) + 1, AMARELO)


def c_chefe(d, img, t, T):
    selo(d)
    g = ease(min(1, max(0, t - 0.2) / 0.6))
    olho(d, 330, 700, 120, coroa=g > 0.4)
    olho(d, 760, 700, 100)
    rotulo(d, 330, 860, "OLHO DOMINANTE", 44, AMARELO)
    # 3 bonequinhos, 2 destacados
    for i in range(3):
        x = 380 + i * 160
        cor = (140, 230, 255) if i < 2 else (150, 150, 160)
        d.ellipse([x - 30, 930, x + 30, 990], fill=cor, outline=O, width=5)
        d.rounded_rectangle([x - 40, 995, x + 40, 1080], radius=20, fill=cor, outline=O, width=5)
    k = pop(min(1, max(0, t - 1.2) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1170, "2 EM CADA 3: O DIREITO", int(54 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1240, "OLHO MANDÃO!", int(52 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="QUAL OLHO?", titulo_y=400, desenho=g_teste, fundo=(MOST1, MOST2),
         fala="Faz isso agora: mira o polegar numa coisa e fecha um olho de cada vez!"),
    dict(tipo="fato", titulo="UM PULA!", desenho=c_pulou, fundo=((90, 150, 210), (12, 30, 60)),
         fala="Com um olho, o dedo pula. Com o outro, fica parado!"),
    dict(tipo="fato", titulo="O CHEFE", desenho=c_chefe, fundo=((200, 90, 110), (50, 10, 22)),
         fala="O parado é o seu olho dominante. E dois em cada três usam o direito. Olho mandão!"),
    dict(tipo="cta", titulo="QUAL OLHO?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(MOST1, MOST2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não pulou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "olho_dominante.mp4"))
