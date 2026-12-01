"""Seu nariz respira mais por uma narina só (CIÊNCIA BIZARRA #14). ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, corpo humano/"você", selo visual sem fala, opinião da MAIA).
Fatos (ciclo nasal: Hasegawa & Kern 1977 "The human nasal cycle", Mayo Clin Proc; Pendolino et al. 2018;
Live Science; UTMB): na maioria das pessoas, o tecido de dentro do nariz incha de um lado e desincha do outro,
então o ar passa mais por uma narina; os lados trocam de turno a cada poucas horas (média ~2–3 h, varia muito),
comandados pelo sistema nervoso autônomo; deitado de lado, a narina de baixo tende a entupir e a de cima a abrir."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #14"
FUNDO1 = (30, 100, 120); FUNDO2 = (6, 24, 32)
PELE = (240, 190, 150); PELE2 = (210, 150, 115); AR = (170, 230, 255); INCHADO = (225, 110, 120)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def nariz(d, cx, cy, s, T, lado_aberto=1):
    """Nariz grande visto de frente; lado_aberto=1 (direita da tela) ou -1. O ar entra pela narina aberta."""
    d.polygon([(cx - 60 * s, cy - 330 * s), (cx + 60 * s, cy - 330 * s), (cx + 150 * s, cy + 40 * s),
               (cx - 150 * s, cy + 40 * s)], fill=PELE, outline=O)
    d.ellipse([cx - 230 * s, cy - 40 * s, cx + 230 * s, cy + 150 * s], fill=PELE, outline=O, width=7)
    for k in (-1, 1):
        nx = cx + k * 95 * s
        aberto = (k == lado_aberto)
        if aberto:
            d.ellipse([nx - 55 * s, cy + 40 * s, nx + 55 * s, cy + 110 * s], fill=(60, 25, 30), outline=O, width=5)
        else:
            d.ellipse([nx - 55 * s, cy + 40 * s, nx + 55 * s, cy + 110 * s], fill=(60, 25, 30), outline=O, width=5)
            d.ellipse([nx - 40 * s, cy + 50 * s, nx + 40 * s, cy + 100 * s], fill=INCHADO, outline=O, width=3)
    # ar entrando pela narina aberta
    nx = cx + lado_aberto * 95 * s
    for i in range(4):
        f = (T * 0.8 + i * 0.25) % 1
        y = cy + 380 * s - f * 280 * s
        x = nx + math.sin(f * 6 + i) * 25 * s
        d.arc([x - 50 * s, y - 20 * s, x + 50 * s, y + 20 * s], 200, 340, fill=AR, width=int(10 * s))


def g_nariz(d, img, t, T, label=True):
    etiqueta(d)
    nariz(d, 540, 960, 1.1, T, lado_aberto=1)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 820, 1200, "ABERTA", int(54 * k) + 1, (150, 255, 170))
            rotulo(d, 260, 1200, "INCHADA", int(54 * k) + 1, INCHADO)


def c_turno(d, img, t, T):
    selo(d)
    lado = 1 if (t % 3.0) < 1.5 else -1
    nariz(d, 540, 820, 0.9, T, lado_aberto=lado)
    # relógio
    rx, ry = 860, 1090
    d.ellipse([rx - 85, ry - 85, rx + 85, ry + 85], fill=(250, 250, 250), outline=O, width=7)
    a = T * 2.5
    d.line([(rx, ry), (rx + math.cos(a) * 60, ry + math.sin(a) * 60)], fill=O, width=7)
    d.line([(rx, ry), (rx, ry - 45)], fill=O, width=9)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 420, 1100, "TROCA DE TURNO", int(54 * k) + 1, AMARELO)
        rotulo(d, 420, 1180, "A CADA POUCAS HORAS", int(40 * k) + 1, (255, 255, 255))


def c_deitado(d, img, t, T):
    # travesseiro + cabeça de lado
    d.rounded_rectangle([150, 950, 930, 1130], radius=70, fill=(235, 235, 250), outline=O, width=7)
    hx, hy = 520, 830
    d.ellipse([hx - 190, hy - 170, hx + 190, hy + 170], fill=PELE, outline=O, width=7)
    d.line([(hx - 90, hy - 30), (hx - 40, hy - 30)], fill=O, width=6)  # olho fechado
    # nariz de perfil apontando para a direita
    d.polygon([(hx + 150, hy - 60), (hx + 260, hy + 40), (hx + 160, hy + 60)], fill=PELE2, outline=O)
    # narina de cima (aberta) e de baixo (entupida)
    d.ellipse([hx + 175, hy + 10, hx + 215, hy + 35], fill=(60, 25, 30))
    for i in range(3):
        f = (T * 0.8 + i * 0.33) % 1
        d.arc([hx + 260 + f * 120, hy - 40, hx + 330 + f * 120, hy + 20], 120, 240, fill=AR, width=8)
    rotulo(d, 420, 600, "z", 46, (255, 255, 255), traduzir=False)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 820, 640, "A DE CIMA ABRE", int(44 * k) + 1, (150, 255, 170))
        rotulo(d, 540, 1210, "A DE BAIXO ENTOPE", int(50 * k) + 1, INCHADO)


def c_cta(d, img, t, T):
    g_nariz(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="UMA SÓ!", titulo_y=400, desenho=g_nariz, fundo=(FUNDO1, FUNDO2),
         fala="Seu nariz quase sempre respira mais por uma narina só!"),
    dict(tipo="fato", titulo="CICLO NASAL", desenho=c_turno, fundo=((70, 60, 120), (16, 14, 32)),
         fala="Um lado incha, o outro abre, e a cada poucas horas eles trocam de turno."),
    dict(tipo="fato", titulo="DE LADO", desenho=c_deitado, fundo=((40, 50, 100), (10, 12, 28)),
         fala="Deitado de lado, a narina de baixo é a que entope. Seu nariz faz rodízio!"),
    dict(tipo="cta", titulo="UMA SÓ!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520, desenho=c_cta,
         fundo=(FUNDO1, FUNDO2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque seu nariz..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "ciclo_nasal.mp4"))
