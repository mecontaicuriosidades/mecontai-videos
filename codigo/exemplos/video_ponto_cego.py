"""Faz o teste do ponto cego na própria tela: fecha o olho esquerdo, olha fixo pro X com o olho direito e aproxima
o rosto da tela devagar — numa certa distância a bolinha some (CIÊNCIA BIZARRA #30). Formato v3 + ESTRATÉGIA DA
SEMANA 07/12: avulso "FAZ O TESTE" jogado na própria tela (sentado, 5 s, sem risco), instrução no 1º segundo,
15–20 s, opinião da MAIA, final em loop.
Fatos (Wikipedia "Blind spot (vision)"; Scientific American "Find Your Blind Spot"; Ramachandran, "Blind spots",
Scientific American 1992; NCBI Bookshelf "Neuroscience" — Purves et al., The Blind Spot): no lugar onde o nervo
óptico sai do olho (disco óptico) não há fotorreceptores, então a imagem que cai ali não é vista; o ponto cego fica
uns 15° para o lado da orelha, por isso com o olho direito olhando o X à esquerda, a bolinha à direita some numa
certa distância; o cérebro preenche o buraco com a cor/textura em volta (preenchimento perceptivo), e a gente
nem percebe. (O ponto cego já apareceu como fato em video_olhos_invertidos de 28/11; aqui é o TESTE na tela.)"""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #30"
AZ1 = (40, 70, 150); AZ2 = (8, 12, 40)
CARTAO = (250, 238, 200); BOLA = (230, 50, 60)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def cartao(d, y0=640, y1=1000, bola=1.0):
    """Cartão de teste: X à esquerda, bolinha à direita (separação larga para funcionar na tela do celular)."""
    d.rounded_rectangle([30, y0, 1050, y1], radius=30, fill=CARTAO, outline=O, width=8)
    cy = (y0 + y1) / 2
    xx = 130
    d.line([(xx - 38, cy - 38), (xx + 38, cy + 38)], fill=O, width=14)
    d.line([(xx + 38, cy - 38), (xx - 38, cy + 38)], fill=O, width=14)
    if bola > 0.02:
        r = 44
        cor = tuple(int(CARTAO[i] + (BOLA[i] - CARTAO[i]) * bola) for i in range(3))
        d.ellipse([950 - r, cy - r, 950 + r, cy + r], fill=cor, outline=None)
    return cy


def olho_icone(d, x, y, fechado=False, s=1.0):
    if fechado:
        d.arc([x - 50 * s, y - 30 * s, x + 50 * s, y + 30 * s], 20, 160, fill=(255, 255, 255), width=int(8 * s))
        for k in (-30, 0, 30):
            d.line([(x + k * s, y + 28 * s), (x + k * 1.2 * s, y + 44 * s)], fill=(255, 255, 255), width=int(5 * s))
    else:
        d.ellipse([x - 55 * s, y - 32 * s, x + 55 * s, y + 32 * s], fill=(255, 255, 255), outline=O, width=int(6 * s))
        d.ellipse([x - 22 * s, y - 22 * s, x + 22 * s, y + 22 * s], fill=(70, 130, 200), outline=O, width=int(4 * s))
        d.ellipse([x - 9 * s, y - 9 * s, x + 9 * s, y + 9 * s], fill=O)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    cartao(d)
    if label:
        olho_icone(d, 380, 1090, fechado=True, s=0.9)
        olho_icone(d, 700, 1090, fechado=False, s=0.9)
        k = pop(min(1, max(0, t - 0.2) / 0.4))
        if k > 0.05:
            rotulo(d, 380, 1160, "FECHA", int(36 * k) + 1, (255, 255, 255))
            rotulo(d, 700, 1160, "OLHA O X", int(36 * k) + 1, (255, 255, 255))
            rotulo(d, 540, 1235, "E CHEGA PERTO DA TELA", int(52 * k) + 1, AMARELO)


def c_some(d, img, t, T):
    selo(d)
    g = ease(min(1, max(0, t - 0.6) / 0.9))
    cy = cartao(d, 620, 960, bola=1 - g)
    # setas de aproximar
    z = 1 + 0.06 * math.sin(T * 2)
    seta(d, 540, 1120, 540, 1040 - 20 * z, cor=(255, 255, 255))
    if g > 0.5:
        rotulo(d, 950, cy - 110, "CADÊ?", 52, AMARELO)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1235, "A BOLINHA SOME!", int(56 * k) + 1, AMARELO)


def c_buraco(d, img, t, T):
    selo(d)
    # olho em corte: luz entra pela frente (esquerda) e chega na retina (direita)
    cx, cy, r = 470, 830, 250
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 250, 245), outline=O, width=8)
    d.arc([cx - r + 18, cy - r + 18, cx + r - 18, cy + r - 18], -80, 80, fill=(230, 90, 90), width=22)  # retina
    d.ellipse([cx - r - 30, cy - 70, cx - r + 40, cy + 70], fill=(150, 200, 240), outline=O, width=6)  # lente
    # nervo óptico saindo atrás
    d.polygon([(cx + r - 30, cy + 30), (cx + r - 30, cy + 100), (1060, cy + 140), (1060, cy + 60)], fill=(240, 200, 120), outline=O)
    g = ease(min(1, max(0, t - 0.4) / 0.8))
    if g > 0:
        hx, hy = cx + r - 22, cy + 65
        d.ellipse([hx - 42 * g, hy - 42 * g, hx + 42 * g, hy + 42 * g], outline=AMARELO, width=10)
    for k in range(3):
        y = cy - 60 + k * 50
        d.line([(80, y), (cx - r - 20, y)], fill=(255, 240, 150), width=6)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 840, 1040, "NERVO DO OLHO", int(40 * k) + 1, (255, 255, 255))
        rotulo(d, 840, 600, "ZERO SENSOR DE LUZ", int(40 * k) + 1, AMARELO)
        rotulo(d, 540, 1235, "O CÉREBRO TAPA O BURACO", int(48 * k) + 1, (140, 240, 140))


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="BOLA SOME", titulo_y=400, desenho=g_teste, fundo=(AZ1, AZ2),
         fala="Faz isso agora: fecha o olho esquerdo, olha pro X e chega perto!"),
    dict(tipo="fato", titulo="SUMIU?", desenho=c_some, fundo=((60, 140, 110), (8, 36, 26)),
         fala="Em algum ponto, a bolinha some!"),
    dict(tipo="fato", titulo="O BURACO", desenho=c_buraco, fundo=((200, 130, 60), (50, 24, 6)),
         fala="Ali sai o nervo do olho: zero sensor de luz. E o cérebro tapa. Remendo ao vivo!"),
    dict(tipo="cta", titulo="BOLA SOME", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(AZ1, AZ2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não sumiu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "ponto_cego.mp4"))
