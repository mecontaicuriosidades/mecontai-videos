"""Flamingo, Parte 2 (BICHOS INSANOS #26). ESTRATÉGIA DA SEMANA 07/12: abre com o fato mais forte (sem recap) e só no
fim diz que a Parte 1 está no canal. Convite sem a palavra proibida.
Fatos (Smithsonian's National Zoo "Why Are Flamingos Pink? And Other Flamingo Facts" e "10 things you didn't know about
flamingos"; San Diego Zoo Wildlife Alliance "Flamingo"; A-Z Animals "Flamingo Chicks Drink Crop Milk That Drains Their
Parents' Color"): o filhote é alimentado com "leite de papo" (crop milk), um líquido vermelho vivo produzido no trato
digestivo superior dos pais; o macho e a fêmea produzem; o leite leva os pigmentos (carotenoides) e, durante a criação,
os pais perdem boa parte do rosa e ficam pálidos.
Importa flamingo/filhote/lago/selo/SERIE e cores de video_flamingo_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, sol, O
import idioma
from video_flamingo_p1 import flamingo, filhote, lago, selo, SERIE, ROSA, ROSA2, CINZA, CINZA2

POR1 = (240, 130, 90); POR2 = (60, 20, 20)
VERM = (230, 40, 50)


def etiqueta(d, parte="P2"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def ninho(d, cx, y):
    d.polygon([(cx - 170, y), (cx + 170, y), (cx + 120, y + 110), (cx - 120, y + 110)], fill=(170, 120, 80), outline=O)
    d.line([(cx - 150, y + 30), (cx + 150, y + 30)], fill=(130, 90, 60), width=6)


def g_leite(d, img, t, T, label=True):
    etiqueta(d)
    # adulto inclinado, cabeça baixa dando leite vermelho ao filhote
    filhote(d, 565, 1110, 0.8, T, lado=-1)
    flamingo(d, 330, 800, 0.75, T, cabeca_baixo=True, boca=1.0)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1235, "LEITE VERMELHO!", int(62 * k) + 1, AMARELO)


def c_pai(d, img, t, T):
    selo(d)
    g = ease(min(1, max(0, t - 0.2) / 0.6))
    flamingo(d, 290, 790, 0.62, T, perna_up=False)
    flamingo(d, 790, 790, 0.62, T, lado=-1, perna_up=False)
    rotulo(d, 290, 1095, "MÃE", 48, (255, 170, 200))
    rotulo(d, 790, 1095, "PAI", 48, (140, 230, 255))
    if g > 0.1:
        # gotinhas de leite saindo do papo dos dois
        for x in (290 + 105, 790 - 105):
            for i in range(3):
                yy = 640 + i * 40 + (T * 50 % 40)
                d.ellipse([x - 12, yy - 12, x + 12, yy + 12], fill=VERM, outline=O, width=3)
    k = pop(min(1, max(0, t - 1.2) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1170, "SAI DO PAPO, NA GARGANTA", int(50 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1240, "LEITE DE PAPO", int(48 * k) + 1, AMARELO)


def c_desbota(d, img, t, T):
    selo(d)
    g = ease(min(1, max(0, t - 0.3) / 1.4))
    pal = tuple(int(ROSA[i] + (240 - ROSA[i]) * g) for i in range(3))
    pal2 = tuple(int(ROSA2[i] + (220 - ROSA2[i]) * g) for i in range(3))
    filhote(d, 535, 1065, 0.7, T, lado=-1)
    flamingo(d, 330, 780, 0.66, T, cabeca_baixo=True, boca=1.0, cor=pal, cor2=pal2)
    # barrinha de cor caindo
    d.rounded_rectangle([880, 560, 930, 900], radius=20, fill=(60, 40, 50), outline=O, width=5)
    h = 330 * (1 - 0.8 * g)
    d.rounded_rectangle([885, 895 - h, 925, 895], radius=16, fill=ROSA)
    rotulo(d, 905, 940, "COR", 36, (255, 170, 200))
    k = pop(min(1, max(0, t - 1.4) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1170, "OS PAIS FICAM PÁLIDOS", int(52 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1240, "AMOR QUE DESBOTA!", int(50 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_leite(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="LEITE?!", titulo_y=400, desenho=g_leite, fundo=(POR1, POR2),
         fala="Esse pássaro dá ao filhote um leite vermelho, que sai da garganta!"),
    dict(tipo="fato", titulo="O PAI TAMBÉM", desenho=c_pai, fundo=((80, 150, 110), (12, 40, 24)),
         fala="É o flamingo! O leite sai do papo, e o pai também produz."),
    dict(tipo="fato", titulo="O PREÇO", desenho=c_desbota, fundo=((90, 110, 200), (14, 18, 56)),
         fala="O leite leva o rosa, e os pais vão ficando pálidos. Amor que desbota!"),
    dict(tipo="cta", titulo="LEITE?!", titulo_y=400, subtitulo="Parte 1 no canal", subtitulo_y=520,
         desenho=c_cta, fundo=(POR1, POR2),
         fala="Parte um no canal. Segue pra ver o próximo Bichos Insanos amanhã! Porque esse pássaro..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "flamingo_p2.mp4"))
