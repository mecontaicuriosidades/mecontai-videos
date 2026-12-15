"""Faz o teste: sentado, costas retas, tenta levantar da cadeira SEM inclinar o corpo — não dá (CIÊNCIA BIZARRA #41).
ESTRATÉGIA DA SEMANA 14/12: avulso "FAZ O TESTE" com o próprio corpo, instrução no 1º segundo, contagem 3-2-1, 15–20 s,
opinião da MAIA, loop. Sem risco (a pessoa só fica sentada).
Fatos (Science Buddies / Scientific American "Balancing Challenges"; Baylor College of Medicine, BioEd Online "Gravity
and Muscles"): sentado, o centro de massa fica sobre o assento, atrás dos pés; pra levantar ele precisa ir pra cima dos
pés, e a gente faz isso inclinando o tronco pra frente. Com as costas na vertical e os pés à frente, não sai do lugar.
Curiosidade, sem conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
import idioma

SERIE = "CIÊNCIA BIZARRA #41"
ROSA1 = (245, 130, 170); ROSA2 = (90, 18, 66)
PELE = (205, 145, 105); CAMISA = (255, 205, 60); CALCA = (50, 90, 170); MADEIRA = (170, 110, 60); CABELO = (45, 30, 30)
VERDE = (90, 220, 120); VERM = (240, 70, 70)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def membro(d, pts, larg, cor):
    for e, c in ((14, O), (0, cor)):
        r = (larg + e) / 2
        d.line(pts, fill=c, width=int(larg + e), joint="curve")
        for x, y in pts:
            d.ellipse([x - r, y - r, x + r, y + r], fill=c)


def pessoa(d, cx, cy, s, T, inclina=0.0, sobe=0.0, forca=0.0, cadeira=True):
    """Pessoa de perfil (olhando pra direita) sentada; (cx, cy) = quadril sentado. inclina em graus; sobe 0..1 = em pé.
    Retorna (centro de massa, x do pé, y do chão)."""
    tre = math.sin(T * 40) * 5 * forca
    chao_y = cy + 230 * s
    if cadeira:
        for x in (-70, 85):
            d.line([(cx + x * s, cy + 50 * s), (cx + x * s, chao_y)], fill=O, width=int(34 * s))
            d.line([(cx + x * s, cy + 50 * s), (cx + x * s, chao_y - 4)], fill=MADEIRA, width=int(20 * s))
        d.rounded_rectangle([cx - 105 * s, cy - 250 * s, cx - 72 * s, cy + 60 * s], radius=10, fill=MADEIRA, outline=O, width=6)
        d.rounded_rectangle([cx - 105 * s, cy + 36 * s, cx + 110 * s, cy + 68 * s], radius=10, fill=MADEIRA, outline=O, width=6)
    pe = (cx + 175 * s, chao_y - 22 * s)
    q = (cx + tre + sobe * 165 * s, cy - sobe * 165 * s)
    joelho = (cx + (170 + 25 * math.sin(sobe * math.pi)) * s, cy + 5 * s)
    a = math.radians(inclina)
    ombro = (q[0] + math.sin(a) * 190 * s, q[1] - math.cos(a) * 190 * s)
    cab = (q[0] + math.sin(a) * 290 * s + 8 * s, q[1] - math.cos(a) * 290 * s)
    membro(d, [q, joelho, pe], 56 * s, CALCA)
    membro(d, [(pe[0], pe[1] + 4 * s), (pe[0] + 55 * s, pe[1] + 8 * s)], 30 * s, (240, 240, 240))
    membro(d, [q, ombro], 92 * s, CAMISA)
    mao = (q[0] + 130 * s, q[1] - 28 * s)
    cot = (ombro[0] + 35 * s, (ombro[1] + mao[1]) / 2 + 45 * s)
    membro(d, [ombro, cot, mao], 34 * s, PELE)
    r = 66 * s
    membro(d, [ombro, cab], 36 * s, PELE)
    d.ellipse([cab[0] - r * 1.08, cab[1] - r * 1.12, cab[0] + r * .95, cab[1] + r * .45], fill=CABELO, outline=O, width=6)
    d.ellipse([cab[0] - r * .55, cab[1] - r * .75, cab[0] + r * 1.05, cab[1] + r], fill=PELE, outline=O, width=6)
    d.ellipse([cab[0] + r * .9, cab[1] - r * .05, cab[0] + r * 1.3, cab[1] + r * .3], fill=PELE, outline=O, width=5)
    d.ellipse([cab[0] - r * .5, cab[1] - r * .1, cab[0] - r * .1, cab[1] + r * .4], fill=PELE, outline=O, width=5)
    ex, ey = cab[0] + r * .55, cab[1] - r * .12
    if forca > 0.3:
        d.line([(ex - 12 * s, ey - 10 * s), (ex + 10 * s, ey), (ex - 12 * s, ey + 10 * s)], fill=O, width=int(7 * s))
        d.ellipse([cab[0] + r * .4, cab[1] + r * .4, cab[0] + r * .8, cab[1] + r * .65], fill=(255, 255, 255), outline=O, width=4)
        for i in range(3):
            u = (T * 1.5 + i / 3) % 1
            x = cab[0] - r + i * 10 - u * 50 * s; y = cab[1] - r - u * 60 * s + i * 24
            d.ellipse([x - 8, y - 12, x + 8, y + 12], fill=(140, 215, 255), outline=O, width=3)
    else:
        d.ellipse([ex - 8 * s, ey - 12 * s, ex + 8 * s, ey + 12 * s], fill=O)
        d.arc([cab[0] + r * .2, cab[1] + r * .2, cab[0] + r * .85, cab[1] + r * .65], 20, 150, fill=O, width=int(6 * s))
    cm = ((q[0] + ombro[0]) / 2 + 25 * s, (q[1] + ombro[1]) / 2 + 40 * s)
    return cm, pe[0] + 25 * s, chao_y


def piso(d, y, cor=(110, 60, 100)):
    d.rectangle([0, y, 1080, 1920], fill=cor); d.line([(0, y), (1080, y)], fill=O, width=8)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    piso(d, 1170)
    f = 1.0 if math.sin(T * 3) > -0.2 else 0.0
    pessoa(d, 470, 960, 0.92, T, forca=f)
    # linha reta das costas
    d.line([(345, 690), (345, 940)], fill=VERDE, width=12)
    seta(d, 860, 940, 860, 710, AMARELO, 20)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 600, 1230, "LEVANTA SEM INCLINAR", int(54 * k) + 1, AMARELO)


def c_colou(d, img, t, T):
    selo(d)
    if t < 1.6:
        n = 3 - int(t / 0.53); u = (t % 0.53) / 0.53
        rotulo(d, 540, 820, str(max(1, n)), int(320 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    piso(d, 1170, (60, 70, 120))
    pessoa(d, 430, 935, 1.02, T, forca=1.0)
    # "chiclete" entre a calça e o assento
    for i in range(6):
        x = 350 + i * 34
        d.line([(x, 955), (x + math.sin(T * 30 + i) * 4, 985)], fill=(255, 150, 210), width=12)
    k = pop(min(1, max(0, t - 1.7) / 0.4))
    if k > 0.05:
        rotulo(d, 800, 720, "NÃO SOBE!", int(62 * k) + 1, (255, 130, 120))
        rotulo(d, 540, 1230, "PARECE COLA!", int(58 * k) + 1, AMARELO)


def c_peso(d, img, t, T):
    selo(d)
    piso(d, 1170, (30, 80, 90))
    # 1ª parte: reto, peso atrás dos pés; 2ª parte: inclina e sobe
    g = ease(min(1, max(0, t - 1.7) / 0.8)); h = ease(min(1, max(0, t - 2.6) / 0.8))
    cm, px, cy = pessoa(d, 400, 986, 0.8, T, inclina=42 * g * (1 - h), sobe=h)
    if h < 0.6:
        cm = (cm[0] + (px - cm[0]) * g, cm[1])
    else:
        cm = (px - 10, cm[1])
    ok = g > 0.8
    c = VERDE if ok else VERM
    for y in range(int(cm[1]), 1165, 34):
        d.line([(cm[0], y), (cm[0], y + 18)], fill=c, width=10)
    d.ellipse([cm[0] - 34, cm[1] - 34, cm[0] + 34, cm[1] + 34], fill=c, outline=O, width=7)
    d.ellipse([cm[0] - 10, cm[1] - 10, cm[0] + 10, cm[1] + 10], fill=(255, 255, 255))
    rotulo(d, 850, 800, "SEU PESO", 50, c)
    rotulo(d, 850, 860, "EM CIMA DOS PÉS" if ok else "ATRÁS DOS PÉS", 40, (255, 255, 255))
    k = pop(min(1, max(0, t - 3.6) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1230, "A FÍSICA TE SEGURA!", int(56 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="LEVANTA!", titulo_y=400, desenho=g_teste, fundo=(ROSA1, ROSA2),
         fala="Faz isso agora: senta com as costas retas e tenta levantar sem inclinar o corpo!"),
    dict(tipo="fato", titulo="COLOU?", desenho=c_colou, fundo=((130, 170, 250), (24, 34, 96)),
         fala="Três, dois, um... Não sobe, né? Parece cola!"),
    dict(tipo="fato", titulo="O MOTIVO", desenho=c_peso, fundo=((100, 210, 200), (8, 56, 66)),
         fala="Seu peso fica atrás dos pés: só inclinando ele vem pra cima. A física te segura!"),
    dict(tipo="cta", titulo="LEVANTA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(ROSA1, ROSA2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Levantou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "cadeira.mp4"))
