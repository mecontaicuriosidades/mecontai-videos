"""Seu fígado cresce de volta (CIÊNCIA BIZARRA #22). Formato v3 + ESTRATÉGIA DA SEMANA 30/11
(15–20 s, corpo humano/"você", selo visual sem fala, 1 frase de opinião da MAIA). Convite sem a palavra proibida.
Fatos (UPMC HealthBeat "Can you live without a liver?": é possível remover de 25% a 65% do fígado e ele cresce de
volta ao tamanho e à função normais em poucos meses; o fígado é o único órgão que se regenera assim; NewYork-
Presbyterian "What you don't know about your liver": as células se dividem e refazem o tecido; doadores vivos
têm o fígado crescendo de volta; UCSF/Mayo Clinic: no transplante intervivos, o pedaço doado e o que fica no
doador crescem). Curiosidade, sem conselho médico."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #22"
VINHO1 = (140, 50, 60); VINHO2 = (32, 10, 14)
FIG = (170, 70, 60); FIG2 = (120, 40, 40)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def figado(d, cx, cy, s, frac=1.0, T=0.0, rosto=True):
    """Fígado cartoon; frac (0.3..1) = quanto do lado direito existe (o resto aparece tracejado)."""
    pts = [(-260, -60), (-150, -130), (40, -140), (230, -110), (270, -60), (180, 20), (30, 90), (-140, 120),
           (-250, 60)]
    P = [(cx + x * s, cy + y * s) for x, y in pts]
    corte = cx + (-260 + 530 * frac) * s
    # contorno do tamanho original (fantasma)
    d.polygon(P, outline=(255, 255, 255, 120), fill=None)
    d.line(P + [P[0]], fill=(255, 220, 220), width=3)
    # parte que existe
    cheio = [(min(x, corte), y) for x, y in P]
    d.polygon(cheio, fill=FIG, outline=O)
    d.line(cheio + [cheio[0]], fill=O, width=6)
    d.line([(cx - 40 * s, cy - 130 * s), (cx - 10 * s, cy + 60 * s)], fill=FIG2, width=max(3, int(8 * s)))
    if rosto and corte > cx:
        for k in (-1, 1):
            ex = cx - 120 * s + k * 35 * s
            d.ellipse([ex - 12 * s, cy - 40 * s, ex + 12 * s, cy - 10 * s], fill=O)
        d.arc([cx - 160 * s, cy - 20 * s, cx - 80 * s, cy + 30 * s], 20, 160, fill=O, width=max(3, int(6 * s)))


def g_figado(d, img, t, T, label=True):
    etiqueta(d)
    f = 0.35 + 0.65 * ((0.5 - 0.5 * math.cos(T * 1.2)) if label else 1.0)
    figado(d, 560, 880, 1.5, frac=f, T=T)
    if f > 0.97:
        brilhos(d, 860, 780, 80, T, n=8)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 560, 1170, "TIRA MAIS DA METADE...", int(54 * k) + 1, AMARELO)


def c_meses(d, img, t, T):
    selo(d)
    g = ease(min(1, max(0, t - 0.3) / 2.2))
    figado(d, 540, 800, 1.1, frac=0.4 + 0.6 * g, T=T)
    # barra de progresso
    d.rounded_rectangle([160, 1030, 920, 1080], radius=25, fill=(40, 20, 24), outline=O, width=4)
    d.rounded_rectangle([160, 1030, 160 + 760 * (0.4 + 0.6 * g), 1080], radius=25, fill=AMARELO)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1160, "VOLTA AO TAMANHO NORMAL", int(48 * k) + 1, (255, 255, 255))


def pessoa(d, cx, cy, s, cor):
    d.ellipse([cx - 55 * s, cy - 260 * s, cx + 55 * s, cy - 150 * s], fill=(240, 190, 150), outline=O, width=5)
    d.rounded_rectangle([cx - 90 * s, cy - 150 * s, cx + 90 * s, cy + 120 * s], radius=int(40 * s), fill=cor,
                        outline=O, width=5)


def c_doador(d, img, t, T):
    g = ease(min(1, max(0, t - 0.8) / 1.6))
    pessoa(d, 280, 950, 1.25, (70, 150, 220))
    pessoa(d, 800, 950, 1.25, (120, 200, 120))
    figado(d, 280, 850, 0.32, frac=0.4 + 0.6 * g, rosto=False)
    figado(d, 800, 850, 0.32, frac=0.4 + 0.6 * g, rosto=False)
    seta(d, 420, 660, 660, 660, cor=AMARELO)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 600, "UM PEDAÇO", int(44 * k) + 1, AMARELO)
        rotulo(d, 280, 1120, "DOADOR", int(44 * k) + 1, (255, 255, 255))
        rotulo(d, 800, 1120, "PACIENTE", int(44 * k) + 1, (255, 255, 255))
    if g > 0.9:
        rotulo(d, 540, 1205, "OS DOIS CRESCEM!", 50, AMARELO)


def c_cta(d, img, t, T):
    g_figado(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="RENASCE!", titulo_y=400, desenho=g_figado, fundo=(VINHO1, VINHO2),
         fala="Seu fígado cresce de volta, mesmo se tirarem mais da metade!"),
    dict(tipo="fato", titulo="EM MESES", desenho=c_meses, fundo=((90, 60, 110), (20, 12, 28)),
         fala="As células se dividem e, em poucos meses, ele volta ao tamanho normal."),
    dict(tipo="fato", titulo="O DOADOR", desenho=c_doador, fundo=((50, 110, 110), (10, 26, 26)),
         fala="Por isso dá pra doar um pedaço em vida: os dois crescem. Fígado de lagartixa!"),
    dict(tipo="cta", titulo="RENASCE!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(VINHO1, VINHO2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque seu fígado..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "figado.mp4"))
