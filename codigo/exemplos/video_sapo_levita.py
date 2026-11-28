"""Sapo que flutuou num ímã (TECNOLOGIA INSANA #7). Formato v3 + ESTRATÉGIA DA SEMANA 23/11.
Fatos (Harvard Gazette 04/2024; Improbable Research 05/10/2010; Guinness World Records; Nobel Prize):
em 1997, na Universidade de Nijmegen (Holanda), Andre Geim e Michael Berry fizeram uma rã viva levitar dentro de
um eletroímã de ~16 tesla (centenas de milhares de vezes o campo magnético da Terra, ~25–65 microtesla).
Funciona por diamagnetismo: a água e os outros materiais do corpo são repelidos de leve por campos fortes, e com
força suficiente o empurrão vence a gravidade. A rã não se machucou. Geim e Berry ganharam o Ig Nobel de Física
em 2000 e Geim ganhou o Nobel de Física de 2010 (grafeno): o primeiro a ganhar os dois (Guinness)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "TECNOLOGIA INSANA #7"
SAPO = (110, 190, 80); SAPO2 = (70, 140, 50); BARRIGA = (220, 235, 170)
METAL = (150, 160, 180); METAL2 = (90, 100, 120); BOBINA = (210, 120, 50)
LAB1 = (40, 30, 90); LAB2 = (10, 8, 30)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def sapo(d, cx, cy, s=1.0, T=0.0, pernas=True):
    """Sapo flutuando de frente, pernas soltas balançando."""
    if pernas:
        bal = math.sin(T * 2) * 12 * s
        for dx in (-1, 1):
            d.line([(cx + dx * 60 * s, cy + 60 * s), (cx + dx * 120 * s, cy + 140 * s + bal), (cx + dx * 90 * s, cy + 200 * s + bal)],
                   fill=SAPO2, width=max(4, int(18 * s)))
            d.ellipse([cx + dx * 90 * s - 28 * s, cy + 190 * s + bal, cx + dx * 90 * s + 28 * s, cy + 215 * s + bal], fill=SAPO2, outline=O, width=3)
            d.line([(cx + dx * 85 * s, cy), (cx + dx * 150 * s, cy + 40 * s - bal)], fill=SAPO2, width=max(4, int(14 * s)))
    d.ellipse([cx - 110 * s, cy - 70 * s, cx + 110 * s, cy + 100 * s], fill=SAPO, outline=O, width=max(3, int(7 * s)))
    d.ellipse([cx - 60 * s, cy - 5 * s, cx + 60 * s, cy + 85 * s], fill=BARRIGA)
    for dx in (-1, 1):
        ex = cx + dx * 55 * s
        d.ellipse([ex - 35 * s, cy - 115 * s, ex + 35 * s, cy - 45 * s], fill=SAPO, outline=O, width=max(3, int(6 * s)))
        d.ellipse([ex - 20 * s, cy - 100 * s, ex + 20 * s, cy - 60 * s], fill=(255, 255, 255), outline=O, width=3)
        d.ellipse([ex - 9 * s, cy - 88 * s, ex + 9 * s, cy - 70 * s], fill=O)
    d.arc([cx - 50 * s, cy - 40 * s, cx + 50 * s, cy + 10 * s], 20, 160, fill=O, width=max(2, int(5 * s)))


def ima_tubo(d, cx, top, bot, w=230):
    """Eletroímã em forma de tubo, visto em corte: paredes com bobinas."""
    for sx in (-1, 1):
        x0 = cx + sx * w
        d.rectangle([min(x0, x0 + sx * 90), top, max(x0, x0 + sx * 90), bot], fill=METAL2, outline=O, width=6)
        for y in range(top + 20, bot - 10, 40):
            d.line([(min(x0, x0 + sx * 90) + 8, y), (max(x0, x0 + sx * 90) - 8, y + 16)], fill=BOBINA, width=8)


def linhas_campo(d, cx, top, bot, T):
    for i in range(5):
        x = cx - 160 + i * 80
        off = (T * 120 + i * 30) % 60
        for y in range(top + int(off), bot, 60):
            d.line([(x, y), (x, y + 25)], fill=CIANO, width=5)


def g_flutua(d, img, t, T, label=True):
    etiqueta(d)
    ima_tubo(d, 540, 560, 1250)
    linhas_campo(d, 540, 560, 1250, T)
    sapo(d, 540, 860 + math.sin(T * 2.2) * 25, 1.1, T)
    brilhos(d, 540, 860, 210, T, 6, AMARELO)
    if label:
        kk = pop(min(1, max(0, t - 0.4) / 0.5))
        if kk > 0.05:
            rotulo(d, 540, 1200, "SEM FIO, SEM TRUQUE", int(46 * kk) + 1, AMARELO)


def c_ima(d, img, t, T):
    selo(d)
    k = ease(t / 1.5)
    # ímã da Terra (pequeno) x ímã do laboratório (enorme)
    d.ellipse([140, 760, 340, 960], fill=(60, 130, 220), outline=O, width=6)
    d.polygon([(190, 800), (260, 790), (290, 860), (230, 900), (180, 870)], fill=(80, 180, 90))
    rotulo(d, 240, 1010, "TERRA", 46, (255, 255, 255))
    r = 120 + 140 * k
    d.rounded_rectangle([700 - r * 0.7, 860 - r, 700 + r * 0.7, 860 + r], 30, fill=METAL2, outline=O, width=7)
    for y in range(int(860 - r) + 25, int(860 + r) - 10, 38):
        d.line([(700 - r * 0.7 + 10, y), (700 + r * 0.7 - 10, y + 14)], fill=BOBINA, width=8)
    rotulo(d, 700, 860, "16 TESLA", 56, AMARELO, traduzir=False)
    kk = pop(min(1, max(0, t - 1.0) / 0.5))
    if kk > 0.05:
        rotulo(d, 540, 1200, "+200 MIL VEZES MAIS FORTE", int(44 * kk) + 1, CIANO)
    rotulo(d, 700, 580, "HOLANDA · 1997", 42, (255, 255, 255))


def c_agua(d, img, t, T):
    selo(d)
    # gotas de água "empurradas" pelo campo: setas pra cima contra a gravidade
    cx = 540
    k = ease(t / 1.2)
    for i in range(6):
        gx = 260 + (i % 3) * 280
        gy = 760 + (i // 3) * 220 - 40 * k
        d.ellipse([gx - 40, gy - 55, gx + 40, gy + 45], fill=(120, 200, 255), outline=O, width=5)
        d.polygon([(gx - 28, gy - 30), (gx, gy - 80), (gx + 28, gy - 30)], fill=(120, 200, 255))
    seta(d, 120, 1180, 120, 900, AMARELO, 14)
    seta(d, 960, 900, 960, 1180, (255, 110, 110), 14)
    rotulo(d, 170, 1240, "ÍMÃ", 44, AMARELO)
    rotulo(d, 930, 1240, "GRAVIDADE", 40, (255, 110, 110))
    kk = pop(min(1, max(0, t - 0.8) / 0.5))
    if kk > 0.05:
        rotulo(d, cx, 640, "A ÁGUA FOGE DO ÍMÃ", int(48 * kk) + 1, (255, 255, 255))


def c_premios(d, img, t, T):
    selo(d)
    # dois troféus: um engraçado (Ig Nobel, 2000) e uma medalha (Nobel, 2010)
    k1 = pop(min(1, t / 0.5))
    k2 = pop(min(1, max(0, t - 1.0) / 0.5))
    # troféu 1
    x = 300
    d.polygon([(x - 90, 700), (x + 90, 700), (x + 50, 860), (x - 50, 860)], fill=(200, 200, 210), outline=O)
    d.rectangle([x - 20, 860, x + 20, 940], fill=(200, 200, 210), outline=O, width=4)
    d.rectangle([x - 80, 940, x + 80, 980], fill=METAL2, outline=O, width=4)
    sapo(d, x, 650, 0.35, T, pernas=False)
    rotulo(d, x, 1040, "IG NOBEL", int(52 * k1) + 1, CIANO, traduzir=False)
    rotulo(d, x, 1100, "2000", 46, (255, 255, 255), traduzir=False)
    if k2 > 0.05:
        x = 780
        d.line([(x - 60, 600), (x, 760)], fill=(40, 90, 200), width=26)
        d.line([(x + 60, 600), (x, 760)], fill=(200, 40, 60), width=26)
        r = 110 * k2
        d.ellipse([x - r, 840 - r, x + r, 840 + r], fill=AMARELO, outline=O, width=7)
        d.ellipse([x - r * 0.6, 840 - r * 0.6, x + r * 0.6, 840 + r * 0.6], outline=(200, 140, 20), width=6)
        rotulo(d, x, 1040, "NOBEL", int(52 * k2) + 1, AMARELO, traduzir=False)
        rotulo(d, x, 1100, "2010", 46, (255, 255, 255), traduzir=False)
    if t > 1.8:
        k3 = pop(min(1, (t - 1.8) / 0.4))
        rotulo(d, 540, 1210, "O PRIMEIRO COM OS DOIS!", int(46 * k3) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_flutua(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="FLUTUOU!", titulo_y=400, desenho=g_flutua, fundo=(LAB1, LAB2),
         fala="Esse sapo flutuou no ar, sem truque! E o fim é o mais louco."),
    dict(tipo="fato", titulo="16 TESLA", desenho=c_ima, fundo=((30, 60, 90), (8, 15, 25)),
         fala="Foi um ímã gigante. Segue a Maia, que tem mais: duzentas mil vezes mais forte que o da Terra."),
    dict(tipo="fato", titulo="O SEGREDO", desenho=c_agua, fundo=((20, 70, 90), (5, 20, 25)),
         fala="A água do corpo foge de ímã forte. Venceu a gravidade, e o sapo saiu inteiro!"),
    dict(tipo="fato", titulo="DOIS PRÊMIOS", desenho=c_premios, fundo=((80, 60, 20), (25, 18, 5)),
         fala="E o cientista ganhou o prêmio da pesquisa engraçada, e depois o Nobel. Que currículo!"),
    dict(tipo="cta", titulo="FLUTUOU!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520, desenho=c_cta,
         fundo=(LAB1, LAB2),
         fala="Segue a Maia: amanhã tem mais Tecnologia Insana. E lembra: esse sapo..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "sapo_levita.mp4"))
