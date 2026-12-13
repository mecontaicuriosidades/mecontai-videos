"""Faz o teste NA TELA: conta as bolinhas pretas da grade — elas piscam e somem, e na verdade são todas brancas
(grade cintilante) (CIÊNCIA BIZARRA #38).
Formato v3 + ESTRATÉGIA DA SEMANA 07/12: avulso "FAZ O TESTE" jogado na própria tela, instrução no 1º segundo, 15–20 s,
opinião da MAIA, final em loop.
Fatos (Wolfram MathWorld "Scintillating Grid Illusion"; Wikipedia "Grid illusion"; Schrauf, Lingelbach & Wist, Vision
Research 1997; Discover Magazine / ScienceAlert sobre ilusões de pontos): numa grade cinza sobre fundo preto com
discos brancos nos cruzamentos, aparecem pontinhos escuros que "piscam" nos cruzamentos para onde você não está olhando
diretamente; os discos são todos brancos. Descoberta por Elke Lingelbach em 1994; a explicação ainda é discutida (a
antiga teoria da inibição lateral não explica tudo). Curiosidade, sem conselho de saúde.
Ao traduzir: NÃO mudar a grade (cores, espessuras e tamanho), senão a ilusão some."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #38"
AZ1 = (80, 100, 210); AZ2 = (10, 14, 52)
CINZA = (128, 128, 128)
BRANCO = (255, 255, 255)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def grade(d, x0, y0, tam, n=5, linha=None, raio=None):
    """Grade cintilante: quadrados pretos, ruas cinzas, discos brancos nos cruzamentos internos.
    Retorna a lista de centros dos discos."""
    passo = tam / n
    linha = linha or passo * 0.16
    raio = raio or linha * 0.72
    d.rectangle([x0 - 8, y0 - 8, x0 + tam + 8, y0 + tam + 8], fill=(0, 0, 0), outline=O, width=6)
    for i in range(1, n):
        p = i * passo
        d.rectangle([x0 + p - linha / 2, y0, x0 + p + linha / 2, y0 + tam], fill=CINZA)
        d.rectangle([x0, y0 + p - linha / 2, x0 + tam, y0 + p + linha / 2], fill=CINZA)
    cs = []
    for i in range(1, n):
        for j in range(1, n):
            x, y = x0 + i * passo, y0 + j * passo
            d.ellipse([x - raio, y - raio, x + raio, y + raio], fill=BRANCO)
            cs.append((x, y))
    return cs


def g_grade(d, img, t, T, label=True):
    etiqueta(d)
    grade(d, 230, 565, 620)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1240, "CONTA AS BOLINHAS PRETAS", int(46 * k) + 1, AMARELO)


def c_brancas(d, img, t, T):
    selo(d)
    cs = grade(d, 230, 565, 620)
    g = min(1, max(0, t - 1.0) / 1.6)
    m = int(len(cs) * g)
    for i, (x, y) in enumerate(cs[:m]):
        d.ellipse([x - 26, y - 26, x + 26, y + 26], outline=(90, 230, 120), width=7)
    k = pop(min(1, max(0, t - 2.2) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1240, "16 BOLINHAS: TODAS BRANCAS!", int(46 * k) + 1, AMARELO)


def cerebro(d, cx, cy, r, T):
    d.ellipse([cx - r, cy - r * 0.75, cx + r, cy + r * 0.75], fill=(245, 160, 190), outline=O, width=8)
    d.line([(cx, cy - r * 0.72), (cx, cy + r * 0.6)], fill=O, width=6)
    for k in (-1, 1):
        for j in range(3):
            y = cy - r * 0.4 + j * r * 0.35
            d.arc([cx + k * r * 0.15 - (r * 0.6 if k < 0 else 0), y - r * 0.15, cx + k * r * 0.15 + (r * 0.6 if k > 0 else 0), y + r * 0.15],
                  200 if k < 0 else -20, 340 if k < 0 else 160, fill=(200, 100, 140), width=6)


def c_nome(d, img, t, T):
    selo(d)
    grade(d, 110, 600, 420, n=4)
    cerebro(d, 790, 780, 170, T)
    # pontinhos pretos "inventados" saindo do cérebro
    for i in range(5):
        u = (T * 0.8 + i / 5) % 1
        x = 640 - u * 220; y = 760 + math.sin(u * 6 + i) * 60
        d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=(0, 0, 0), outline=BRANCO, width=3)
    k = pop(min(1, max(0, t - 0.4) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1100, "GRADE CINTILANTE", int(56 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1165, "1994", int(46 * k) + 1, CIANO, traduzir=False)
    k2 = pop(min(1, max(0, t - 1.8) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 1245, "OLHO MENTIROSO!", int(52 * k2) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_grade(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="QUANTAS?", titulo_y=400, desenho=g_grade, fundo=(AZ1, AZ2),
         fala="Faz isso agora: conta quantas bolinhas pretas tem nessa grade!"),
    dict(tipo="fato", titulo="PISCOU?", desenho=c_brancas, fundo=((230, 170, 60), (70, 40, 6)),
         fala="Elas piscam e somem! Mas são dezesseis, e todas brancas!"),
    dict(tipo="fato", titulo="TEM NOME", desenho=c_nome, fundo=((200, 90, 160), (50, 10, 40)),
         fala="É a grade cintilante: o cérebro inventa as bolinhas pretas! Olho mentiroso!"),
    dict(tipo="cta", titulo="QUANTAS?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(AZ1, AZ2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não viu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "grade_cintilante.mp4"))
