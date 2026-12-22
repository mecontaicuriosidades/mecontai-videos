"""Faz o teste: dois dedos de leve no pescoço e puxa o ar devagar — o coração acelera; soltando o ar, ele desacelera
(CIÊNCIA BIZARRA #63). Sozinho, sem objeto, contagem 3-2-1, respiração normal e lenta, sem prender o ar e sem risco.
Fatos: arritmia sinusal respiratória — a frequência do coração sobe na inspiração e cai na expiração; é normal e costuma ser
mais forte em crianças e jovens (Cleveland Clinic "Sinus Arrhythmia"; Children's Hospital of The King's Daughters "Sinus
arrhythmia"). O vídeo não traz conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #63"
F1 = (240, 110, 120); F2 = (120, 20, 50)
PELE = (190, 135, 95); PELE2 = (160, 110, 75); CAB = (25, 20, 20); BLUSA = (40, 160, 150)
CORA = (235, 50, 70); CORA2 = (170, 20, 45); AR = (190, 235, 255)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def coracao(d, cx, cy, r, cor=CORA):
    d.ellipse([cx - r, cy - r * .9, cx, cy + r * .1], fill=cor, outline=O, width=8)
    d.ellipse([cx, cy - r * .9, cx + r, cy + r * .1], fill=cor, outline=O, width=8)
    d.polygon([(cx - r * .97, cy - r * .2), (cx, cy + r * 1.05), (cx + r * .97, cy - r * .2)], fill=cor, outline=O)
    d.ellipse([cx - r * .9, cy - r * .82, cx - r * .06, cy + r * .02], fill=cor)
    d.ellipse([cx + r * .06, cy - r * .82, cx + r * .9, cy + r * .02], fill=cor)
    d.ellipse([cx - r * .6, cy - r * .6, cx - r * .3, cy - r * .35], fill=(255, 170, 180))


def batida(T, bpm):
    f = bpm / 60.0
    u = (T * f) % 1
    return 1 + .18 * max(0, 1 - u * 5)


def pessoa(d, cx, cy, s, T, puxa=0.0):
    """Busto de perfil 3/4 com dois dedos no pescoço; puxa 0..1 = peito cheio de ar."""
    w = max(5, int(8 * s))
    inf = 1 + .08 * puxa
    d.rounded_rectangle([cx - 250 * s * inf, cy + 200 * s, cx + 250 * s * inf, cy + 540 * s], radius=int(130 * s), fill=BLUSA, outline=O, width=w)
    d.rectangle([cx - 50 * s, cy + 120 * s, cx + 50 * s, cy + 220 * s], fill=PELE, outline=O, width=w)  # pescoço
    el(d, cx, cy - 10 * s, 160 * s, 172 * s, CAB, w)
    el(d, cx, cy, 130 * s, 150 * s, PELE, w)
    d.chord([cx - 134 * s, cy - 152 * s, cx + 134 * s, cy - 20 * s], 180, 360, fill=CAB)
    for sx in (-1, 1):
        ex, ey = cx + sx * 50 * s, cy + 4 * s
        d.arc([ex - 22 * s, ey - 12 * s, ex + 22 * s, ey + 14 * s], 20, 160, fill=O, width=w)
    el(d, cx, cy + 52 * s, 26 * s, 18 * s, PELE2, max(3, w - 3))
    el(d, cx, cy + 105 * s, 18 * s * (1 + .5 * puxa), 12 * s * (1 + .5 * puxa), (120, 40, 50), max(3, w - 4))
    # braço com dois dedos no lado do pescoço
    ombro = (cx + 200 * s, cy + 280 * s); cot = (cx + 300 * s, cy + 420 * s); mao = (cx + 120 * s, cy + 235 * s)
    membro(d, [ombro, cot, mao], 70 * s, BLUSA)
    el(d, mao[0], mao[1], 44 * s, 40 * s, PELE, w)
    for k in range(2):
        d.line([(mao[0] - 10 * s, mao[1] - 10 * s + k * 26 * s), (cx + 42 * s, cy + 158 * s + k * 28 * s)], fill=O, width=int(30 * s))
        d.line([(mao[0] - 10 * s, mao[1] - 10 * s + k * 26 * s), (cx + 42 * s, cy + 158 * s + k * 28 * s)], fill=PELE, width=int(18 * s))


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    puxa = .5 + .5 * math.sin(T * 1.4)
    pessoa(d, 470, 790, 1.0, T, puxa=puxa)
    k = batida(T, 60 + 25 * puxa)
    coracao(d, 860, 1080, 70 * k)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1238, "PUXA O AR DEVAGAR", int(58 * k) + 1, AMARELO)


def setas_ar(d, x, y, T, entra):
    for j in range(3):
        u = ((T * .9) + j / 3) % 1
        if entra: xx = x + 200 - 200 * u
        else: xx = x + 200 * u
        d.line([(xx, y + j * 40 - 40), (xx + 70, y + j * 40 - 40)], fill=AR, width=10)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    puxando = u < 1.9
    bpm = 85 if puxando else 60
    k = batida(T, bpm)
    coracao(d, 540, 850, 190 * k)
    setas_ar(d, 90, 1040, T, entra=puxando)
    k2 = pop(min(1, (u if puxando else u - 1.9) / .3))
    if puxando:
        rotulo(d, 540, 1150, "PUXA: ACELERA!", int(60 * k2) + 1, (255, 230, 120))
    else:
        rotulo(d, 540, 1150, "SOLTA: FREIA!", int(60 * k2) + 1, AR)


def ecg(d, x0, x1, y, T, prog):
    """Linha de batimentos: as batidas ficam mais juntas na inspiração e mais separadas na expiração."""
    pts = []; x = x0; fase = 0.0
    xe = x0 + (x1 - x0) * prog
    while x < xe:
        esp = 55 + 95 * (1 + math.sin(fase)) / 2  # espaço entre batidas oscila com a respiração
        if x + esp > x1: break
        pts += [(x, y), (x + esp * .4, y), (x + esp * .5, y - 90), (x + esp * .6, y + 40), (x + esp * .7, y)]
        x += esp; fase += .9
    pts.append((min(x, xe), y))
    if len(pts) > 1: d.line(pts, fill=(140, 255, 170), width=8, joint="curve")


def c_nome(d, img, t, T):
    selo(d)
    d.rounded_rectangle([70, 600, 1010, 1060], radius=40, fill=(15, 25, 35), outline=O, width=9)
    ecg(d, 110, 970, 860, T, ease(min(1, t / 1.6)))
    k = pop(min(1, max(0, t - .4) / .4))
    if k > .05:
        rotulo(d, 300, 680, "PUXA", int(44 * k) + 1, (255, 230, 120))
        rotulo(d, 780, 680, "SOLTA", int(44 * k) + 1, AR)
    k = pop(min(1, max(0, t - 1.6) / .4))
    if k > .05: rotulo(d, 540, 1120, "É NORMAL!", int(56 * k) + 1, (190, 255, 200))
    k = pop(min(1, max(0, t - 2.6) / .4))
    if k > .05: rotulo(d, 540, 1238, "CORAÇÃO DANÇARINO!", int(56 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ACELEROU?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: dois dedos de leve no pescoço... e puxa o ar bem devagar!"),
    dict(tipo="fato", titulo="SENTIU?", desenho=c_contagem, fundo=((255, 200, 120), (200, 90, 30)),
         fala="Três, dois, um... acelerou? Agora solta o ar devagar: desacelerou!"),
    dict(tipo="fato", titulo="TEM NOME", desenho=c_nome, fundo=((120, 200, 255), (20, 60, 140)),
         fala="Seu coração dança com a respiração. Chama arritmia sinusal respiratória, e é normal!"),
    dict(tipo="cta", titulo="ACELEROU?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não sentiu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "coracao_respira.mp4"))
