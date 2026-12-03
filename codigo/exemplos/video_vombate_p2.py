"""Vombate, Parte 2 (BICHOS INSANOS #18). Formato v3 + ESTRATÉGIA DA SEMANA 30/11 (15–20 s).
Fatos (National Geographic; WWF Austrália; Australian Museum): o vombate cava tocas e, ameaçado, entra de cabeça e
bloqueia a entrada com a traseira, que é dura (pele muito grossa e placa de cartilagem, quase sem rabo), e aguenta
mordidas e arranhões do predador; a bolsa da fêmea (marsupial) abre para trás, para não entrar terra no filhote
enquanto ela cava. Importa desenhos de video_vombate_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma
from video_vombate_p1 import vombate, cubo, selo, SERIE, PELO, PELO2, NARIZ

TERRA1 = (120, 85, 50); TERRA2 = (40, 26, 14)
TOCA = (35, 22, 12)


def etiqueta(d, parte="P2"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def bumbum(d, cx, cy, s, T, brilho=True):
    """Traseira do vombate vista de trás, tapando a toca: um disco duro."""
    d.ellipse([cx - 230 * s, cy - 200 * s, cx + 230 * s, cy + 200 * s], fill=PELO, outline=O, width=7)
    d.ellipse([cx - 170 * s, cy - 140 * s, cx + 170 * s, cy + 140 * s], fill=(175, 150, 120), outline=O, width=5)
    # placas
    for a in range(0, 360, 60):
        r = math.radians(a + 30)
        x, y = cx + math.cos(r) * 85 * s, cy + math.sin(r) * 85 * s
        d.ellipse([x - 38 * s, y - 38 * s, x + 38 * s, y + 38 * s], fill=(195, 170, 140), outline=O, width=4)
    d.ellipse([cx - 14 * s, cy + 150 * s, cx + 14 * s, cy + 178 * s], fill=PELO2, outline=O, width=3)  # rabinho
    # patas de trás
    for k in (-1, 1):
        d.rounded_rectangle([cx + k * 150 * s - 40 * s, cy + 150 * s, cx + k * 150 * s + 40 * s, cy + 240 * s],
                            radius=int(15 * s), fill=PELO2, outline=O, width=5)
    if brilho:
        brilhos(d, cx, cy, 260 * s, T, n=6)


def raposa(d, x, y, s, T):
    """Predador genérico (cara de raposa) mordendo."""
    m = abs(math.sin(T * 9)) * 18 * s
    d.polygon([(x, y - 60 * s), (x + 150 * s, y - 20 * s), (x + 150 * s, y + 20 * s), (x, y + 60 * s)],
              fill=(220, 110, 40), outline=O)
    d.polygon([(x + 150 * s, y - 20 * s), (x + 230 * s, y - 10 * s - m), (x + 150 * s, y)], fill=(220, 110, 40),
              outline=O)
    d.polygon([(x + 150 * s, y), (x + 230 * s, y + 10 * s + m), (x + 150 * s, y + 20 * s)], fill=(240, 230, 220),
              outline=O)
    d.polygon([(x + 20 * s, y - 55 * s), (x + 50 * s, y - 120 * s), (x + 80 * s, y - 45 * s)], fill=(200, 90, 30),
              outline=O)
    d.ellipse([x + 70 * s, y - 30 * s, x + 90 * s, y - 10 * s], fill=O)


def g_escudo(d, img, t, T, label=True):
    etiqueta(d)
    # buraco da toca
    d.ellipse([240, 600, 840, 1140], fill=TOCA, outline=O, width=8)
    bumbum(d, 540, 860, 1.05, T, brilho=label)
    if label:
        k = pop(min(1, max(0, t - 0.5) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1200, "BUMBUM BLINDADO", int(60 * k) + 1, AMARELO)


def c_toca(d, img, t, T):
    # corte do chão: túnel com o vombate entrando e a traseira na porta; predador mordendo sem efeito
    selo(d)
    d.rectangle([0, 560, 1080, 1260], fill=(110, 80, 45))
    d.rectangle([0, 540, 1080, 575], fill=(90, 150, 70))
    d.rounded_rectangle([380, 760, 1100, 980], radius=100, fill=TOCA, outline=O, width=6)
    entra = ease(min(1, t / 1.0))
    vombate(d, 760 + 60 * entra, 870, 0.55, T, lado=1, anda=False)
    raposa(d, 100, 870, 0.9, T)
    if int(T * 4) % 2 == 0:
        rotulo(d, 380, 720, "NHAC!", 50, (255, 120, 120))
    k = pop(min(1, max(0, t - 0.4) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1070, "O DO COCÔ EM CUBO", int(50 * k) + 1, AMARELO)
        rotulo(d, 540, 1160, "PELE GROSSA + CARTILAGEM", int(44 * k) + 1, (255, 255, 255))


def c_bolsa(d, img, t, T):
    # vombate cavando com a bolsa virada para trás e o filhote espiando, terra voando para a frente
    d.rectangle([0, 1060, 1080, 1260], fill=(110, 80, 45))
    vombate(d, 560, 820, 0.85, T, lado=1)
    # bolsa na barriga abrindo para trás
    bx, by = 430, 900
    d.ellipse([bx - 70, by - 40, bx + 90, by + 70], fill=(175, 135, 95), outline=O, width=5)
    d.ellipse([bx - 75, by - 10, bx - 15, by + 50], fill=(60, 40, 25), outline=O, width=4)
    # filhote espiando (cabecinha)
    d.ellipse([bx - 70, by - 5, bx - 20, by + 45], fill=PELO, outline=O, width=4)
    d.ellipse([bx - 55, by + 10, bx - 45, by + 20], fill=O)
    # terra voando para a frente (patas da frente cavando)
    for i in range(7):
        f = (T * 1.3 + i * 0.14) % 1
        x = 820 + f * 200
        y = 1000 - math.sin(f * 3.14) * 160 + i * 6
        d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=(130, 95, 55), outline=O, width=3)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 300, 640, "BOLSA", int(52 * k) + 1, AMARELO)
        rotulo(d, 300, 700, "PRA TRÁS", int(52 * k) + 1, AMARELO)
        seta(d, 300, 740, 380, 860, cor=AMARELO)
        rotulo(d, 860, 1130, "TERRA", int(46 * k) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_escudo(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ESCUDO!", titulo_y=400, desenho=g_escudo, fundo=(TERRA1, TERRA2),
         fala="Esse bicho tem um escudo no bumbum!"),
    dict(tipo="fato", titulo="VOMBATE", desenho=c_toca, fundo=((60, 90, 130), (14, 20, 34)),
         fala="É o vombate, o do cocô em cubo. Na toca, ele tapa a porta com o bumbum duro."),
    dict(tipo="fato", titulo="DE RÉ", desenho=c_bolsa, fundo=((90, 70, 110), (22, 16, 30)),
         fala="E a bolsa do filhote abre pra trás, pra não entrar terra. Um tratorzinho com bebê!"),
    dict(tipo="cta", titulo="ESCUDO!", titulo_y=400, subtitulo="Parte 1 no perfil", subtitulo_y=520,
         desenho=c_cta, fundo=(TERRA1, TERRA2),
         fala="Segue pra ver o próximo Bichos Insanos amanhã! Porque esse bicho..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "vombate_p2.mp4"))
