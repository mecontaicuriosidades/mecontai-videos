"""Elefante, Parte 2 (BICHOS INSANOS #27). ESTRATÉGIA DA SEMANA 07/12: abre com o fato mais forte, sem recap, e só no
fim diz "Parte um no canal". 15–20 s, opinião da MAIA, final em loop. Convite sem a palavra proibida.
Fatos (Stanford Report 2007 e 2009, Caitlin O'Connell-Rodwell; KQED Deep Look "How Elephants Listen ... With Their Feet";
National Wildlife Federation "Secret Sounds of Elephants" 2005): os elefantes soltam roncos graves que também viajam
pelo chão como vibração e outros elefantes sentem esse tremor de longe (dezenas de km em condições boas); quem sente
são receptores de vibração (corpúsculos de Pacini) concentrados na borda dos pés e também a tromba; para "ouvir"
melhor, a manada congela, se inclina pra frente na ponta dos pés e às vezes levanta uma pata.
Importa elefante/chao/selo/SERIE e cores de video_elefante_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma
from video_elefante_p1 import elefante, chao, selo, SERIE, CINZA, CINZA2

NOI1 = (60, 90, 170); NOI2 = (10, 14, 40)


def etiqueta(d, parte="P2"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def ondas(d, cx, y, T, cor=(255, 220, 90), n=4, larg=520):
    for i in range(n):
        u = (T * 0.7 + i / n) % 1
        r = 60 + u * larg
        a = int(255 * (1 - u))
        d.arc([cx - r, y - r * 0.18, cx + r, y + r * 0.18], 0, 180, fill=cor + (a,), width=8)


def g_pes(d, img, t, T, label=True):
    etiqueta(d)
    chao(d, 1120, (150, 110, 60))
    ondas(d, 540, 1130, T)
    elefante(d, 470, 868, 0.85, T, curva=-0.6, inclina=1.0, pe_up=0.6 + 0.2 * math.sin(T * 3))
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1235, "OUVE PELO CHÃO", int(52 * k) + 1, AMARELO)


def c_ronco(d, img, t, T):
    selo(d)
    chao(d, 1050, (120, 150, 80))
    # elefante que ronca (esq.) e o que sente (dir.), longe
    elefante(d, 260, 900, 0.5, T, curva=0.6)
    elefante(d, 860, 945, 0.35, T, lado=-1, curva=-0.5, inclina=1.0, pe_up=0.6)
    g = ease(min(1, max(0, t - 0.3) / 1.5))
    # vibração correndo pelo chão
    for i in range(5):
        x = 360 + ((T * 260 + i * 110) % 440)
        if x < 360 + 440 * g:
            d.line([(x - 30, 1080), (x - 10, 1060), (x + 10, 1100), (x + 30, 1080)], fill=(255, 220, 90), width=8)
    rotulo(d, 260, 610, "RONCO GRAVE", 46, (255, 255, 255))
    k = pop(min(1, max(0, t - 1.5) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1170, "QUILÔMETROS PELO CHÃO", int(50 * k) + 1, AMARELO)


def pe(d, cx, cy, T):
    """Sola do pé gigante vista de baixo, com sensores na borda."""
    d.ellipse([cx - 260, cy - 210, cx + 260, cy + 210], fill=CINZA, outline=O, width=10)
    d.ellipse([cx - 200, cy - 150, cx + 200, cy + 150], fill=CINZA2, outline=None)
    for i in range(5):  # unhas
        a = math.pi * (1.15 + i * 0.175)
        x, y = cx + math.cos(a) * 230, cy + math.sin(a) * 180
        d.ellipse([x - 34, y - 24, x + 34, y + 24], fill=(250, 245, 225), outline=O, width=5)
    for i in range(18):  # sensores piscando na borda
        a = i * 2 * math.pi / 18
        x, y = cx + math.cos(a) * 205, cy + math.sin(a) * 160
        on = math.sin(T * 8 + i) > 0
        r = 14 if on else 9
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 220, 90) if on else (200, 170, 90), outline=O, width=3)


def c_sensores(d, img, t, T):
    selo(d)
    pe(d, 540, 820, T)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 560, "SENSORES DE VIBRAÇÃO", int(48 * k) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 2.2) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 1100, "SE INCLINA PRA OUVIR", int(48 * k2) + 1, (140, 230, 255))
        rotulo(d, 540, 1180, "TELEFONE DE CHÃO!", int(54 * k2) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_pes(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="PELOS PÉS!", titulo_y=400, desenho=g_pes, fundo=(NOI1, NOI2),
         fala="Esse bicho escuta com os pés!"),
    dict(tipo="fato", titulo="ELEFANTE", desenho=c_ronco, fundo=((230, 160, 80), (70, 30, 8)),
         fala="É o elefante! O ronco grave dele corre pelo chão, por quilômetros."),
    dict(tipo="fato", titulo="O SEGREDO", desenho=c_sensores, fundo=((90, 170, 140), (10, 44, 36)),
         fala="Os pés têm sensores de vibração, e ele se inclina pra frente pra ouvir melhor. Telefone de chão!"),
    dict(tipo="cta", titulo="PELOS PÉS!", titulo_y=400, subtitulo="Parte 1 no canal", subtitulo_y=520,
         desenho=c_cta, fundo=(NOI1, NOI2),
         fala="Parte um no canal. Segue pra ver o próximo Bichos Insanos amanhã! Porque esse bicho..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "elefante_p2.mp4"))
