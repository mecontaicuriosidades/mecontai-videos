"""Faz o teste NA TELA: olha fixo pro pontinho do coração azul-turquesa até a contagem acabar e depois olha pro branco —
aparece um coração vermelho/rosado que não está na tela (pós-imagem negativa) (CIÊNCIA BIZARRA #36).
Formato v3 + ESTRATÉGIA DA SEMANA 07/12: avulso "FAZ O TESTE" jogado na própria tela (como o Stroop e o ponto cego),
instrução no 1º segundo, ~20 s, opinião da MAIA, final em loop. O coração e o pontinho ficam NO MESMO LUGAR nas cenas
1 e 2 (para o olho não sair do ponto) e a cena 3 é tela branca.
Fatos (Scientific American "Bring Science Home: Afterimages"; Science News Explores "Discover the science behind
afterimages"; Illusions Index "Negative Afterimages"): olhando fixo uma cor, as células da retina sensíveis a ela
(cones) se adaptam/"cansam" e respondem menos; ao olhar pro branco, as outras respondem mais e o cérebro vê a cor oposta
(complementar) — de turquesa sai vermelho/rosado. Sem risco (só olhar), sem conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #36"
TURQ = (0, 215, 215)
CINZA_F = (55, 55, 62)
HX, HY = 540, 830  # centro do coração (fixo nas cenas 1 e 2)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def coracao(d, cx, cy, r, cor, contorno=None):
    pts = []
    for i in range(120):
        a = i / 120 * 2 * math.pi
        x = 16 * math.sin(a) ** 3
        y = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
        pts.append((cx + x * r / 16, cy + y * r / 16))
    d.polygon(pts, fill=cor, outline=contorno)


def ponto(d):
    d.ellipse([HX - 14, HY - 14, HX + 14, HY + 14], fill=(0, 0, 0))


def tela_teste(d, contagem=None):
    d.rectangle([0, 0, 1080, 1920], fill=CINZA_F)
    coracao(d, HX, HY, 290, TURQ)
    ponto(d)
    if contagem is not None:
        rotulo(d, 540, 1215, contagem, 84, (255, 255, 255), traduzir=False)


def _conta(T):
    """Segundos que faltam até o fim da cena 2 (quando a tela fica branca)."""
    c = CENAS[1]
    fim = c.get("_ini", 4.5) + c.get("_dur", 3.5)
    return str(max(1, math.ceil(fim - T)))


def g_teste(d, img, t, T, label=True):
    if label:
        tela_teste(d, _conta(T))
    else:
        tela_teste(d)
    etiqueta(d)


def c_continua(d, img, t, T):
    tela_teste(d, _conta(T))
    selo(d)


def c_branco(d, img, t, T):
    d.rectangle([0, 0, 1080, 1920], fill=(255, 255, 255))
    ponto(d)
    k = pop(min(1, max(0, t - 2.4) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1120, "COR QUE NÃO ESTÁ NA TELA!", int(46 * k) + 1, (230, 70, 90))
        rotulo(d, 540, 1200, "O OLHO CANSOU DO AZUL", int(44 * k) + 1, (40, 150, 200))


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="NÃO PISCA!", titulo_y=400, desenho=g_teste, fundo=(CINZA_F, CINZA_F),
         fala="Faz isso agora: olha fixo pro pontinho preto, e não pisca até o fim da contagem!"),
    dict(tipo="fato", titulo="CONTINUA...", desenho=c_continua, fundo=(CINZA_F, CINZA_F),
         fala="Continua olhando... três, dois, um..."),
    dict(tipo="fato", titulo="OLHA AQUI!", desenho=c_branco, fundo=((255, 255, 255), (255, 255, 255)),
         fala="Agora olha pro branco! Um coração vermelho? Seu olho cansou do azul e inventou a cor oposta!"),
    dict(tipo="cta", titulo="NÃO PISCA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(CINZA_F, CINZA_F),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não viu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "pos_imagem.mp4"))
