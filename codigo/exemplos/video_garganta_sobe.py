"""Faz o teste: dedos de leve na GARGANTA e engole a saliva — ela SOBE e desce (CIÊNCIA BIZARRA #87).
VAGA OUTLIER (estratégia de 28/12): família GARGANTA E RESPIRAÇÃO (como "engole e respira", 3.820 views), com um
teste NOVO. Sozinho e sem objeto, contagem 3-2-1, sem risco (só engolir a própria saliva, sem apertar).
Fatos: ao engolir, músculos acima do osso hioide puxam o hioide e a laringe (o "gogó") pra cima e pra frente
(elevação hiolaríngea); isso ajuda a epiglote a virar e tampar a entrada do ar e ajuda a abrir a entrada do esôfago
(Physiopedia "Anatomy and Physiology of Deglutition"; Johns Hopkins Medicine "Swallowing Exercises: Larynx-Lifting
Exercises", manobra de Mendelsohn: sentir com os dedos o gogó no ponto mais alto). O vídeo de 15/12 (engolir) falou da
epiglote; este mostra o MOVIMENTO da laringe, que dá pra sentir com os dedos."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #87"
F1 = (130, 60, 190); F2 = (40, 15, 80)
PELE = (250, 205, 170); PELE2 = (215, 160, 125); CAB = (150, 70, 30); BLUSA = (60, 190, 160)
LARINGE = (255, 150, 160); ESOF = (240, 180, 120); TAMPA = (255, 220, 90); AR = (150, 220, 255)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def gole_fase(T, per=2.4):
    """0..1..0: o gogó sobe e desce uma vez a cada 'per' segundos."""
    u = (T % per) / per
    return math.sin(min(1, u / .5) * math.pi) if u < .5 else 0.0


def pessoa(d, cx, cy, s, T, sobe=0.0, dedos=True):
    """Pessoa de frente, do peito pra cima; (cx, cy) = centro do rosto. sobe (0..1) levanta o gogó.
    Devolve (x, y) do gogó."""
    w = max(4, int(7 * s))
    # ombros e blusa
    d.rounded_rectangle([cx - 260 * s, cy + 260 * s, cx + 260 * s, cy + 520 * s], radius=int(110 * s), fill=BLUSA, outline=O, width=w)
    # pescoço
    d.rectangle([cx - 75 * s, cy + 110 * s, cx + 75 * s, cy + 300 * s], fill=PELE, outline=O, width=w)
    gx, gy = cx, cy + (235 - 55 * sobe) * s
    el(d, gx, gy, 24 * s, 20 * s, PELE2, max(3, w - 3))
    # cabeça
    d.ellipse([cx - 160 * s, cy - 190 * s, cx + 160 * s, cy + 170 * s], fill=PELE, outline=O, width=w)
    d.chord([cx - 175 * s, cy - 215 * s, cx + 175 * s, cy + 40 * s], 180, 360, fill=CAB, outline=O, width=w)
    for k in (-1, 1):
        el(d, cx + k * 60 * s, cy + 10 * s, 16 * s, 20 * s, (255, 255, 255), max(2, w - 3))
        el(d, cx + k * 60 * s, cy + 14 * s, 8 * s, 10 * s, O, 0)
        el(d, cx + k * 105 * s, cy + 70 * s, 22 * s, 13 * s, (250, 160, 150), 0)
    # boca fechada (engolindo)
    d.line([(cx - 30 * s, cy + 100 * s), (cx + 30 * s, cy + 100 * s)], fill=O, width=w)
    # dedos de leve no pescoço (mão vindo de baixo, lado direito da tela)
    if dedos:
        for i in range(2):
            x = cx + (30 + i * 34) * s
            d.line([(x + 60 * s, cy + 470 * s), (x, gy + 10 * s)], fill=O, width=int(46 * s))
            d.line([(x + 60 * s, cy + 470 * s), (x, gy + 10 * s)], fill=PELE2, width=int(32 * s))
            el(d, x, gy + 10 * s, 16 * s, 16 * s, PELE2, max(2, w - 4))
    return gx, gy


def corte(d, cx, cy, s, T, sobe=0.0):
    """Corte de perfil da garganta (olhando pra direita): laringe (rosa) na frente, esôfago atrás.
    sobe (0..1): laringe sobe, epiglote tampa o ar e o esôfago abre."""
    w = max(4, int(7 * s))
    X = lambda x: cx + x * s
    Y = lambda y: cy + y * s
    lift = -70 * sobe
    # contorno do pescoço
    d.rounded_rectangle([X(-200), Y(-320), X(200), Y(330)], radius=int(60 * s), fill=PELE, outline=O, width=w)
    # esôfago (atrás, à esquerda) — abre quando sobe
    larg = 40 + 40 * sobe
    d.rectangle([X(-110 - larg / 2), Y(-200), X(-110 + larg / 2), Y(320)], fill=ESOF, outline=O, width=w)
    # traqueia/laringe (na frente, à direita), sobe junto
    d.rounded_rectangle([X(20), Y(-150) + lift * s, X(140), Y(320)], radius=int(30 * s), fill=LARINGE, outline=O, width=w)
    for i in range(5):
        yy = Y(-60 + i * 70) + lift * s * (1 - i / 6)
        d.line([(X(30), yy), (X(130), yy)], fill=(220, 110, 120), width=max(3, w - 2))
    # gogó (saliência na frente)
    el(d, X(150), Y(-100) + lift * s, 26 * s, 34 * s, LARINGE, w)
    # epiglote: tampinha que vira por cima da entrada do ar quando sobe
    ex, ey = X(80), Y(-160) + lift * s
    ang = math.radians(-80 + 75 * sobe)
    tx, ty = ex + math.cos(ang) * 120 * s, ey + math.sin(ang) * 120 * s
    d.line([(ex, ey), (tx, ty)], fill=O, width=int(44 * s))
    d.line([(ex, ey), (tx, ty)], fill=TAMPA, width=int(28 * s))
    rotulo(d, X(80), Y(-270), "AR", int(40 * s), (255, 255, 255))
    rotulo(d, X(-110), Y(-270), "COMIDA", int(34 * s), (255, 255, 255))
    # ar descendo (só quando não engole)
    if sobe < .3:
        for i in range(3):
            u = (T * 1.3 + i / 3) % 1
            y = Y(-300) + u * 260 * s
            d.line([(X(80), y), (X(80), y + 40 * s)], fill=AR, width=max(4, int(10 * s)))
    return (X(150), Y(-100) + lift * s), (ex, ey), (X(-110), Y(0))


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    sobe = gole_fase(T) if label else 0.0
    gx, gy = pessoa(d, 540, 810, 1.0, T, sobe=sobe)
    if label:
        k = pop(min(1, max(0, t - .4) / .5))
        if k > .05:
            seta(d, 230, 1040, gx - 40, gy, AMARELO, 12)
            rotulo(d, 200, 1100, "DEDOS AQUI", int(48 * k) + 1, AMARELO)
        k = pop(min(1, max(0, t - 1.0) / .5))
        if k > .05: rotulo(d, 540, 1245, "E ENGOLE A SALIVA!", int(50 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    sobe = math.sin(min(1, max(0, u - .2) / 1.4) * math.pi)
    gx, gy = pessoa(d, 540, 810, 1.0, T, sobe=sobe)
    k = pop(min(1, max(0, u - .3) / .4))
    if k > .05: rotulo(d, 540, 560, "SUBIU E DESCEU!", int(60 * k) + 1, (255, 255, 255))
    if u > .3:
        seta(d, 870, gy + 60, 870, gy - 60, AMARELO, 12)
    k = pop(min(1, max(0, u - 2.0) / .4))
    if k > .05:
        seta(d, 220, 1080, gx - 35, gy + 5, AMARELO, 12)
        rotulo(d, 200, 1140, "O GOGÓ!", int(56 * k) + 1, AMARELO)


def c_elevador(d, img, t, T):
    selo(d)
    sobe = gole_fase(T + .3, per=2.6) if t > .8 else 0.0
    (gx, gy), (ex, ey), (sx, sy) = corte(d, 540, 900, 1.05, T, sobe=sobe)
    k1 = pop(min(1, max(0, t - .2) / .4))
    if k1 > .05: rotulo(d, 540, 520, "ELA SOBE PRA...", int(58 * k1) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 1.6) / .4))
    if k2 > .05:
        seta(d, 900, 700, ex + 40, ey - 20, AMARELO, 12)
        rotulo(d, 880, 650, "TAMPAR O AR", int(44 * k2) + 1, TAMPA)
    k3 = pop(min(1, max(0, t - 3.0) / .4))
    if k3 > .05:
        seta(d, 190, 1080, sx - 30, sy + 80, AMARELO, 12)
        rotulo(d, 200, 1130, "ABRIR A COMIDA", int(42 * k3) + 1, ESOF)
    k4 = pop(min(1, max(0, t - 4.6) / .4))
    if k4 > .05: rotulo(d, 540, 1250, "ELEVADOR NA GARGANTA!", int(50 * k4) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ELA SOBE!", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: dedos de leve na garganta, e engole a saliva. Sentiu?"),
    dict(tipo="fato", titulo="SENTIU?", desenho=c_contagem, fundo=((255, 235, 200), (230, 140, 70)),
         fala="Três, dois, um... engoliu? A garganta subiu e desceu! É a laringe, o seu gogó!"),
    dict(tipo="fato", titulo="O ELEVADOR", desenho=c_elevador, fundo=((210, 240, 255), (50, 120, 200)),
         fala="Ela sobe pra uma tampinha fechar o caminho do ar, e pra abrir a passagem da comida. Elevador na garganta!"),
    dict(tipo="cta", titulo="ELA SOBE!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não sentiu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "garganta_sobe.mp4"))
