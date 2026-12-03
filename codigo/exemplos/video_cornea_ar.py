"""Seu olho tem uma parte que respira direto do ar (CIÊNCIA BIZARRA #18). ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, corpo humano/"você", selo visual sem fala, opinião da MAIA).
Fatos (MSD/Merck Manual; NCBI StatPearls "Anatomy, Head and Neck, Eye Cornea"; Christopher Baird, West Texas A&M
"Science Questions" 2015): a córnea, a "janela" transparente da frente do olho, não tem vasos sanguíneos (é
avascular, o que ajuda a ser transparente); com o olho aberto, ela recebe oxigênio principalmente direto do ar,
dissolvido na lágrima; com o olho fechado (dormindo), o oxigênio vem dos vasos da parte de dentro da pálpebra."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #18"
CEU1 = (60, 150, 200); CEU2 = (12, 36, 60)
PELE = (240, 190, 150); IRIS = (70, 130, 200); VIDRO = (190, 240, 255)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def bolinhas_o2(d, T, alvo_x, alvo_y, n=8, raio=330, label=True):
    """Bolinhas de oxigênio vindo do ar até um ponto."""
    for i in range(n):
        a = i * 2 * math.pi / n + 0.3
        f = (T * 0.5 + i * 0.13) % 1
        x = alvo_x + math.cos(a) * raio * (1 - f)
        y = alvo_y + math.sin(a) * raio * 0.7 * (1 - f)
        d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=(150, 220, 255), outline=O, width=4)
        if label:
            rotulo(d, x, y, "O2", 24, (255, 255, 255), traduzir=False)


def olho_frente(d, cx, cy, s, T):
    w, h = 300 * s, 170 * s
    d.ellipse([cx - w, cy - h, cx + w, cy + h], fill=PELE, outline=O, width=7)
    d.ellipse([cx - w * 0.92, cy - h * 0.9, cx + w * 0.92, cy + h * 0.9], fill=(250, 250, 250), outline=O, width=5)
    # vasinhos no branco (mas não na córnea)
    for k in (-1, 1):
        x0 = cx + k * w * 0.85
        d.line([(x0, cy - 20 * s), (x0 - k * 60 * s, cy - 40 * s), (x0 - k * 110 * s, cy - 30 * s)],
               fill=(230, 90, 90), width=4)
        d.line([(x0, cy + 30 * s), (x0 - k * 70 * s, cy + 50 * s)], fill=(230, 90, 90), width=4)
    r = 110 * s
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=IRIS, outline=O, width=5)
    d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45], fill=O)
    # brilho da córnea (vidro)
    d.ellipse([cx - r * 1.12, cy - r * 1.12, cx + r * 1.12, cy + r * 1.12], outline=VIDRO, width=int(6 * s))
    d.ellipse([cx + r * 0.2, cy - r * 0.6, cx + r * 0.5, cy - r * 0.3], fill=(255, 255, 255))


def g_olho(d, img, t, T, label=True):
    etiqueta(d)
    olho_frente(d, 540, 860, 1.2, T)
    bolinhas_o2(d, T, 540, 860, n=10, raio=430)
    if label:
        k = pop(min(1, max(0, t - 0.5) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1150, "DIRETO DO AR!", int(64 * k) + 1, AMARELO)
            rotulo(d, 540, 1230, "OXIGÊNIO", int(44 * k) + 1, (150, 220, 255))


def c_cornea(d, img, t, T):
    selo(d)
    # olho de perfil: globo + cúpula transparente na frente
    cx, cy = 460, 860
    d.ellipse([cx - 260, cy - 260, cx + 260, cy + 260], fill=(250, 250, 250), outline=O, width=7)
    for i in range(5):
        a = math.radians(120 + i * 30)
        x, y = cx + math.cos(a) * 250, cy + math.sin(a) * 250
        d.line([(x, y), (x + math.cos(a + 3.14) * 90, y + math.sin(a + 3.14) * 90)], fill=(230, 90, 90), width=5)
    d.chord([cx + 150, cy - 160, cx + 360, cy + 160], -90, 90, fill=(225, 248, 255), outline=O, width=6)
    d.rectangle([cx + 190, cy - 90, cx + 225, cy + 90], fill=IRIS, outline=O, width=4)
    bolinhas_o2(d, T, cx + 300, cy, n=6, raio=220)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 840, 620, "CÓRNEA", int(54 * k) + 1, CIANO)
        seta(d, 820, 660, 790, 760, cor=CIANO)
        rotulo(d, 540, 1170, "ZERO VASOS DE SANGUE", int(50 * k) + 1, (255, 150, 150))
        rotulo(d, 540, 1240, "PRA FICAR TRANSPARENTE", int(42 * k) + 1, (255, 255, 255))


def c_dormindo(d, img, t, T):
    # olho fechado com a pálpebra mostrando vasinhos por dentro; "z"
    cx, cy = 540, 860
    w, h = 320, 180
    d.ellipse([cx - w, cy - h, cx + w, cy + h], fill=PELE, outline=O, width=7)
    d.arc([cx - w * 0.9, cy - 50, cx + w * 0.9, cy + 50], 10, 170, fill=O, width=9)
    # corte: vasinhos da pálpebra levando oxigênio
    for i in range(6):
        x = cx - 230 + i * 92
        d.line([(x, cy - 120), (x + 20, cy - 60), (x - 10, cy - 10)], fill=(230, 60, 70), width=6)
    for i in range(4):
        f = (T * 0.8 + i * 0.25) % 1
        y = cy - 110 + f * 100
        x = cx - 150 + i * 100
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(150, 220, 255), outline=O, width=3)
    for i in range(3):
        f = (T * 0.5 + i * 0.33) % 1
        rotulo(d, 860 + i * 30, 660 - f * 120, "z", 40 + i * 12, (220, 220, 255), traduzir=False)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1120, "OXIGÊNIO DA PÁLPEBRA", int(48 * k) + 1, AMARELO)
        rotulo(d, 540, 1200, "PLANO B!", int(54 * k) + 1, (150, 255, 170))


def c_cta(d, img, t, T):
    g_olho(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="RESPIRA!", titulo_y=400, desenho=g_olho, fundo=(CEU1, CEU2),
         fala="Seu olho tem um pedaço que respira direto do ar!"),
    dict(tipo="fato", titulo="A CÓRNEA", desenho=c_cornea, fundo=((40, 60, 110), (10, 14, 30)),
         fala="É a córnea, a janelinha da frente. Ela não tem vaso de sangue: pega oxigênio do ar."),
    dict(tipo="fato", titulo="E DORMINDO?", desenho=c_dormindo, fundo=((60, 40, 100), (14, 10, 26)),
         fala="E de olho fechado? Ela puxa dos vasinhos da pálpebra. Plano B de fábrica!"),
    dict(tipo="cta", titulo="RESPIRA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520, desenho=c_cta,
         fundo=(CEU1, CEU2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque seu olho..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "cornea_ar.mp4"))
