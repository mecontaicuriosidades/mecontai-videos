"""Faz o teste: engole a saliva e tenta respirar ao mesmo tempo — não dá (CIÊNCIA BIZARRA #39).
ESTRATÉGIA DA SEMANA 14/12: avulso "FAZ O TESTE" feito com o PRÓPRIO CORPO (garganta), instrução no 1º segundo,
contagem 3-2-1 na tela para fazer junto, 15–20 s, opinião da MAIA, final em loop. Sem risco (um gole de saliva).
Fatos (Cleveland Clinic "Epiglottis"; NNUH Speech and Language Therapy "The Normal Swallow"; Speech Pathology
Australia "Swallowing"): ao engolir, a respiração para por um instante e a epiglote (uma aba de cartilagem) dobra
sobre a entrada da laringe/traqueia, fechando o caminho do ar para a comida/saliva ir pro esôfago; a gente engole
centenas de vezes por dia (fala-se em ~500–700). Curiosidade, sem conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
import idioma

SERIE = "CIÊNCIA BIZARRA #39"
VERDE1 = (165, 205, 70); VERDE2 = (26, 56, 10)
PELE = (240, 195, 160); PELE2 = (205, 150, 115); CABELO = (90, 55, 35)
AR = (120, 220, 255); SALIVA = (90, 150, 255); VERM = (240, 70, 70)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def cabeca(d, cx, cy, s, T, gole=0.0, ar=True, trava=False):
    """Cabeça de perfil olhando pra direita; gole 0..1 = gota de saliva descendo pela garganta."""
    w = max(3, int(7 * s))
    # pescoço
    d.rectangle([cx - 70 * s, cy + 120 * s, cx + 60 * s, cy + 380 * s], fill=PELE, outline=O, width=w)
    d.ellipse([cx - 190 * s, cy - 190 * s, cx + 170 * s, cy + 190 * s], fill=PELE, outline=O, width=w)
    # cabelo
    d.chord([cx - 200 * s, cy - 205 * s, cx + 170 * s, cy + 120 * s], 180, 330, fill=CABELO, outline=O, width=w)
    d.ellipse([cx - 210 * s, cy - 120 * s, cx - 90 * s, cy + 110 * s], fill=CABELO, outline=O, width=w)
    # nariz
    d.polygon([(cx + 160 * s, cy - 40 * s), (cx + 225 * s, cy + 40 * s), (cx + 155 * s, cy + 50 * s)], fill=PELE, outline=O)
    d.line([(cx + 160 * s, cy - 40 * s), (cx + 225 * s, cy + 40 * s), (cx + 155 * s, cy + 50 * s)], fill=O, width=w)
    # olho
    ex, ey = cx + 80 * s, cy - 40 * s
    if trava:
        d.line([(ex - 22 * s, ey - 16 * s), (ex + 22 * s, ey + 4 * s)], fill=O, width=w)
    d.ellipse([ex - 22 * s, ey - 20 * s, ex + 22 * s, ey + 20 * s], fill=(255, 255, 255), outline=O, width=max(2, int(4 * s)))
    d.ellipse([ex - 2 * s, ey - 10 * s, ex + 16 * s, ey + 10 * s], fill=O)
    # boca fechada e bochecha
    d.line([(cx + 110 * s, cy + 95 * s), (cx + 160 * s, cy + 92 * s)], fill=O, width=w)
    d.ellipse([cx + 40 * s, cy + 30 * s, cx + 100 * s, cy + 70 * s], fill=(245, 160, 150))
    # orelha
    d.ellipse([cx - 60 * s, cy - 40 * s, cx + 0 * s, cy + 50 * s], fill=PELE2, outline=O, width=max(2, int(5 * s)))
    # garganta (linha tracejada) e a gota
    gx0, gy0 = cx + 120 * s, cy + 110 * s
    gx1, gy1 = cx - 5 * s, cy + 370 * s
    for k in range(8):
        u0, u1 = k / 8, (k + 0.5) / 8
        d.line([(gx0 + (gx1 - gx0) * u0, gy0 + (gy1 - gy0) * u0), (gx0 + (gx1 - gx0) * u1, gy0 + (gy1 - gy0) * u1)],
               fill=PELE2, width=max(3, int(8 * s)))
    if gole > 0:
        x = gx0 + (gx1 - gx0) * gole; y = gy0 + (gy1 - gy0) * gole
        d.polygon([(x, y - 30 * s), (x - 18 * s, y), (x + 18 * s, y)], fill=SALIVA)
        d.ellipse([x - 18 * s, y - 16 * s, x + 18 * s, y + 20 * s], fill=SALIVA, outline=O, width=max(2, int(4 * s)))
    # ar entrando pelo nariz
    if ar:
        for i in range(3):
            u = (T * 1.2 + i / 3) % 1
            x = cx + 420 * s - u * 200 * s; y = cy + 40 * s + i * 22 * s
            d.line([(x, y), (x + 70 * s, y)], fill=AR, width=max(4, int(10 * s)))
    if trava:
        bx, by = cx + 300 * s, cy + 40 * s
        for a, b in (((-40, -40), (40, 40)), ((40, -40), (-40, 40))):
            d.line([(bx + a[0] * s, by + a[1] * s), (bx + b[0] * s, by + b[1] * s)], fill=O, width=int(30 * s))
            d.line([(bx + a[0] * s, by + a[1] * s), (bx + b[0] * s, by + b[1] * s)], fill=VERM, width=int(18 * s))


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    g = (T * 0.5) % 1
    cabeca(d, 470, 760, 1.0, T, gole=g, ar=True)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 600, 1225, "ENGOLE E RESPIRA JUNTO", int(50 * k) + 1, AMARELO)


def c_trava(d, img, t, T):
    selo(d)
    if t < 1.6:
        n = 3 - int(t / 0.53)
        u = (t % 0.53) / 0.53
        rotulo(d, 540, 820, str(max(1, n)), int(320 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    cabeca(d, 470, 740, 0.95, T, gole=0.55, ar=True, trava=True)
    k = pop(min(1, max(0, t - 1.7) / 0.4))
    if k > 0.05:
        rotulo(d, 540, 1225, "O AR TRAVA NO GOLE!", int(54 * k) + 1, AMARELO)


def c_tampa(d, img, t, T):
    selo(d)
    # corte da garganta: traqueia (frente, direita) e esôfago (atrás, esquerda)
    d.rounded_rectangle([300, 600, 780, 680], radius=40, fill=(240, 150, 140), outline=O, width=8)
    d.rectangle([340, 660, 460, 1180], fill=(230, 140, 130), outline=O, width=8)   # esôfago
    d.rectangle([600, 660, 740, 1180], fill=(250, 230, 225), outline=O, width=8)   # traqueia
    for y in range(720, 1170, 60):
        d.line([(604, y), (736, y)], fill=(210, 190, 185), width=8)
    # epiglote abrindo/fechando
    fecha = 0.5 + 0.5 * math.sin(T * 2.5)
    a = math.radians(-80 + 70 * fecha)
    px, py = 600, 640
    tx, ty = px + math.cos(a) * 150, py + math.sin(a) * 150
    d.line([(px, py), (tx, ty)], fill=O, width=34)
    d.line([(px, py), (tx, ty)], fill=(255, 210, 90), width=22)
    if fecha > 0.6:
        # gole descendo pelo esôfago
        u = (fecha - 0.6) / 0.4
        y = 700 + 420 * u
        d.ellipse([370, y - 24, 430, y + 24], fill=SALIVA, outline=O, width=5)
    else:
        for i in range(3):
            u = (T * 1.4 + i / 3) % 1
            y = 680 + u * 460
            seta(d, 670, y, 670, y + 50, AR, 10)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 860, 560, "EPIGLOTE", int(46 * k) + 1, (255, 210, 90))
        rotulo(d, 400, 1230, "COMIDA", int(40 * k) + 1, (255, 255, 255))
        rotulo(d, 670, 1230, "AR", int(40 * k) + 1, AR)
    k2 = pop(min(1, max(0, t - 1.8) / 0.5))
    if k2 > 0.05:
        rotulo(d, 900, 900, "CENTENAS", int(40 * k2) + 1, (255, 255, 255))
        rotulo(d, 900, 950, "DE GOLES", int(40 * k2) + 1, (255, 255, 255))
        rotulo(d, 900, 1000, "POR DIA", int(40 * k2) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ENGOLE!", titulo_y=400, desenho=g_teste, fundo=(VERDE1, VERDE2),
         fala="Faz isso agora: engole a saliva e tenta respirar ao mesmo tempo!"),
    dict(tipo="fato", titulo="TRAVOU?", desenho=c_trava, fundo=((240, 110, 110), (70, 12, 20)),
         fala="Três, dois, um... Não dá, né? O ar trava no gole!"),
    dict(tipo="fato", titulo="A TAMPINHA", desenho=c_tampa, fundo=((80, 190, 200), (8, 44, 56)),
         fala="É a epiglote: uma tampinha que fecha o ar a cada gole. Porteira da garganta!"),
    dict(tipo="cta", titulo="ENGOLE!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(VERDE1, VERDE2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Conseguiu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "engolir.mp4"))
