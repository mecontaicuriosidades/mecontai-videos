"""Seu olho NÃO consegue ler a tela tremendo, mas lê quando é a CABEÇA que balança (CIÊNCIA BIZARRA #77).
Gancho "IMPOSSÍVEL" (estratégia de 21/12), teste sozinho e sem objeto (só o celular na mão), contagem 3-2-1;
balançar a cabeça DE LEVE (sem tontura).
Fatos: reflexo vestíbulo-ocular — o labirinto do ouvido interno sente o movimento da cabeça e faz os olhos girarem no
sentido contrário, mantendo a imagem parada na retina; é um reflexo muito rápido (latência de poucos milésimos de
segundo, ~10 ms), por isso dá para ler balançando a cabeça, mas não quando o papel/tela é que balança: aí o olho tem
de perseguir o alvo, um movimento bem mais lento (Wikipedia "Vestibulo-ocular reflex"; Cleveland Clinic
"Vestibulo-Ocular Reflex (VOR)"; NCBI StatPearls "Physiology, Vestibulo Ocular Reflex")."""
import math, sys, random
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #77"
F1 = (190, 240, 90); F2 = (40, 130, 40)
PELE = (245, 200, 165); CAB = (90, 55, 40); TELA = (250, 250, 245); CEL = (40, 45, 60)
LAB = (255, 170, 90)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def treme(T, amp):
    r = random.Random(int(T * 30))
    return r.uniform(-amp, amp), r.uniform(-amp * .6, amp * .6)


def celular(d, cx, cy, palavra, T, amp=0, w=380, h=560):
    dx, dy = treme(T, amp) if amp else (0, 0)
    x, y = cx + dx, cy + dy
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=50, fill=CEL, outline=O, width=8)
    d.rounded_rectangle([x - w / 2 + 22, y - h / 2 + 40, x + w / 2 - 22, y + h / 2 - 40], radius=24, fill=TELA)
    rotulo(d, x, y, palavra, 60, (60, 70, 200))
    # mão segurando (dedos dos lados e polegar embaixo)
    for j in range(3):
        d.rounded_rectangle([x + w / 2 - 20, y + 20 + j * 62, x + w / 2 + 45, y + 70 + j * 62], radius=24, fill=PELE, outline=O, width=6)
    d.rounded_rectangle([x - w / 2 - 45, y + 90, x - w / 2 + 20, y + 150], radius=24, fill=PELE, outline=O, width=6)


def cabeca(d, cx, cy, s, T, gira=0.0, olho=0.0, labirinto=False):
    """Cabeça de frente; gira (-1..1) desloca o rosto (cabeça virando); olho (-1..1) = para onde as pupilas olham."""
    w = max(4, int(7 * s))
    gx = gira * 40 * s
    el(d, cx, cy, 170 * s, 190 * s, PELE, w)
    d.chord([cx - 175 * s, cy - 200 * s, cx + 175 * s, cy + 60 * s], 180, 360, fill=CAB, outline=O, width=w)
    for k in (-1, 1):
        el(d, cx + k * 172 * s, cy + 20 * s, 28 * s, 45 * s, PELE, w)
        ex = cx + gx + k * 65 * s
        el(d, ex, cy + 20 * s, 42 * s, 34 * s, (255, 255, 255), max(3, w - 2))
        el(d, ex + olho * 18 * s, cy + 22 * s, 17 * s, 17 * s, (60, 40, 30), 0)
    d.arc([cx + gx - 50 * s, cy + 80 * s, cx + gx + 50 * s, cy + 130 * s], 20, 160, fill=O, width=w)
    if labirinto:
        lx, ly = cx + 172 * s, cy + 20 * s
        for a0 in (0, 120, 240):
            d.arc([lx - 30 * s, ly - 30 * s, lx + 30 * s, ly + 30 * s], a0, a0 + 100, fill=LAB, width=int(12 * s))
        el(d, lx, ly, 10 * s, 10 * s, LAB, 3)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    celular(d, 540, 900, "BANANA", T, amp=38)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1240, "CONSEGUE LER?", int(60 * k) + 1, AMARELO)


def c_teste(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    if u < 1.6:
        celular(d, 540, 960, "CABEÇA", T, amp=40)
        rotulo(d, 540, 560, "TELA TREMENDO...", 56, (255, 255, 255))
    else:
        celular(d, 540, 960, "CABEÇA", T, amp=0)
        k = pop(min(1, (u - 1.6) / .4))
        rotulo(d, 540, 540, "AGORA BALANÇA A", int(52 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 605, "CABEÇA, DE LEVE!", int(52 * k) + 1, AMARELO)
        for k2 in (-1, 1):
            seta(d, 540 + k2 * 260, 1240, 540 + k2 * 360, 1240, (255, 255, 255), 10)


def c_segredo(d, img, t, T):
    selo(d)
    g = math.sin(T * 5)
    cabeca(d, 540, 900, 1.15, T, gira=g, olho=-g, labirinto=t > 1.0)
    k = pop(min(1, max(0, t - .2) / .4))
    if k > .05:
        seta(d, 300 + 60 * g, 620, 420 + 60 * g, 620, (255, 255, 255), 10)
        rotulo(d, 200, 620, "CABEÇA", int(44 * k) + 1, (255, 255, 255))
        seta(d, 780 - 60 * g, 620, 660 - 60 * g, 620, AMARELO, 10)
        rotulo(d, 890, 620, "OLHO", int(44 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 1.0) / .4))
    if k > .05:
        seta(d, 820, 1105, 760, 960, LAB, 10)
        rotulo(d, 800, 1150, "OUVIDO DE DENTRO", int(42 * k) + 1, LAB)
    k = pop(min(1, max(0, t - 3.6) / .4))
    if k > .05: rotulo(d, 540, 1238, "ESTABILIZADOR DE FÁBRICA!", int(50 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="LÊ ISSO!", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Seu olho NÃO consegue ler a tela tremendo... mas lê com a cabeça tremendo!"),
    dict(tipo="fato", titulo="TENTA!", desenho=c_teste, fundo=((200, 180, 255), (80, 50, 170)),
         fala="Três, dois, um... tenta ler! Agora parou: balança a cabeça de leve, e continua lendo."),
    dict(tipo="fato", titulo="O SEGREDO", desenho=c_segredo, fundo=((255, 200, 150), (200, 90, 50)),
         fala="O ouvido de dentro sente a cabeça mexer e gira o olho pro lado contrário, em milésimos de segundo. Estabilizador de fábrica!"),
    dict(tipo="cta", titulo="LÊ ISSO!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! E lembra..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "tela_balanca.mp4"))
