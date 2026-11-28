"""VÍDEO LONGO (16:9): 8 segredos do seu corpo que parecem mentira (série Ciência Bizarra — corpo humano).
Roteiro novo, com mais contexto e pelo menos 1 fato novo por item; desenhos dos Shorts ampliados + desenho novo (sacada).
Uso: python3 video_longo_segredos_corpo.py saida.mp4   |   folha: python3 video_longo_segredos_corpo.py --folha f.jpg [inicio]
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from motor_longo import render_longo, folha
from motor import fnt, AMARELO, CIANO
import video_brilho_humano as bh, video_olhos_invertidos as oi, video_coracao as co, video_cerebro as ce
import video_ossos as os_, video_esqueleto as es, video_fabrica_sangue as fs, video_rabo_embriao as re_

SEM_SELO = (440, 1290)  # corta o selo "SEGUE A MAIA +" dos desenhos dos Shorts v3

BRILHO = ((20, 70, 60), (5, 20, 25))
OLHO = ((30, 60, 110), (8, 15, 40))
CORACAO = ((120, 20, 45), (40, 5, 15))
CEREBRO = ((70, 40, 110), (20, 10, 45))
OSSO = ((50, 70, 130), (15, 20, 50))
ESQ = ((60, 40, 100), (18, 10, 40))
SANGUE = ((130, 25, 45), (35, 5, 12))
RABO = ((90, 30, 70), (25, 8, 22))
NOITE = ((25, 20, 70), (5, 5, 25))


def v_sacada(d, img, t, T):
    """Desenho novo (vertical): os dois olhos pulando de um ponto a outro; no pulo, a visão 'desliga'."""
    ciclo = (T * 3) % 1.0  # 3 pulos por segundo
    lado = int(T * 3) % 2
    k = min(1.0, ciclo / 0.15)  # o pulo dura ~0,15 do ciclo
    x_ini, x_fim = (-55, 55) if lado == 0 else (55, -55)
    dx = x_ini + (x_fim - x_ini) * k
    for cx in (370, 710):
        cy = 760
        d.ellipse([cx - 150, cy - 95, cx + 150, cy + 95], fill=(250, 250, 250), outline=(20, 20, 40), width=8)
        d.ellipse([cx + dx - 58, cy - 58, cx + dx + 58, cy + 58], fill=(70, 130, 200))
        d.ellipse([cx + dx - 28, cy - 28, cx + dx + 28, cy + 28], fill=(15, 15, 25))
        d.ellipse([cx + dx + 8, cy - 22, cx + dx + 22, cy - 8], fill=(255, 255, 255))
    if ciclo < 0.15:  # durante o pulo: tela "apaga"
        d.rectangle([180, 520, 900, 1000], fill=(0, 0, 0, 150))
        d.text((540, 760), "VISÃO DESLIGADA", font=fnt(64), fill=(255, 120, 120), anchor="mm", stroke_width=6, stroke_fill=(10, 15, 40))
    # setas do pulo
    for i, x in enumerate((420, 660)):
        d.arc([x - 120, 520, x + 120, 680], 200, 340, fill=AMARELO, width=8)
    d.text((540, 1120), "PULA ~3 VEZES POR SEGUNDO", font=fnt(56), fill=CIANO, anchor="mm", stroke_width=5, stroke_fill=(10, 15, 40))


def v_altura(d, img, t, T):
    """Régua de manhã/noite (versão do longo: o '+1 cm' só aparece de manhã)."""
    O, olhos, rotulo = os_.O, os_.olhos, os_.rotulo
    d.rectangle([150, 450, 230, 1200], fill=(255, 230, 120), outline=O, width=6)
    for k in range(16): d.line([(150, 470 + k * 46), (190 if k % 2 else 210, 470 + k * 46)], fill=O, width=4)
    manha = (t % 4) < 2
    topo = 560 if manha else 600
    d.ellipse([480, topo, 620, topo + 140], fill=(252, 214, 188), outline=O, width=7)
    olhos(d, 550, topo + 60, T, 50, 13)
    d.rounded_rectangle([460, topo + 140, 640, 1000], 50, fill=CIANO, outline=O, width=7)
    for s in (-1, 1): d.line([(550 + s * 50, 1000), (550 + s * 60, 1200)], fill=O, width=36)
    d.line([(240, topo), (470, topo)], fill=(255, 80, 80), width=6)
    rotulo(d, 830, 700, "MANHÃ" if manha else "NOITE", 64, AMARELO if manha else CIANO)
    if manha and t > 0.5: rotulo(d, 830, 820, "+1 cm", 80, (120, 255, 120))


def _v(x):
    """Aceita função ou (função, recorte)."""
    return (x, None) if callable(x) else x


def item(n, nome, sub, fundo, abre, fatos, ficha, cap):
    vert_abre, fala_abre = abre
    va, ra = _v(vert_abre)
    cena = dict(tipo="abre", item=n, nome=nome, subtitulo=sub, vert=va, fundo=fundo, fala=fala_abre, capitulo=cap)
    if ra: cena["recorte"] = ra
    cenas = [cena]
    for titulo, vert, f, fala in fatos:
        v, r = _v(vert)
        c = dict(tipo="fato", item=n, titulo=titulo, vert=v, fundo=f or fundo, fala=fala)
        if r: c["recorte"] = r
        cenas.append(c)
    num, titulo, vert, fala, extra = ficha
    v, r = _v(vert)
    c = dict(tipo="ficha", item=n, numero=num, titulo=titulo, vert=v, fundo=fundo, fala=fala, **extra)
    if r: c["recorte"] = r
    cenas.append(c)
    return cenas


CENAS = [
    dict(tipo="abre", item=None, nome="8 SEGREDOS DO SEU CORPO QUE PARECEM MENTIRA", subtitulo="e o número 1 aconteceu antes de você nascer",
         vert=bh.g_brilha, fundo=NOITE, capitulo="Abertura",
         fala="Seu corpo brilha no escuro. Seus olhos enxergam tudo de cabeça pra baixo. E dentro dos seus ossos, uma fábrica faz dois milhões de células por segundo. "
              "Hoje são oito segredos do seu corpo que parecem mentira, do menos ao mais absurdo. E o número um aconteceu com você antes de você nascer."),
]

CENAS += item(8, "VOCÊ BRILHA NO ESCURO", "luz de verdade", BRILHO,
    (bh.g_brilha, "Número oito: você brilha no escuro. E não é jeito de falar. O seu corpo solta luz de verdade, agora mesmo, enquanto você assiste."),
    [("ESCURO TOTAL", (bh.c_japao, SEM_SELO), ((25, 35, 60), (5, 8, 20)),
      "Em dois mil e nove, cientistas do Japão colocaram voluntários num quarto totalmente escuro, na frente de câmeras tão sensíveis que captam uma única partícula de luz. E as câmeras registraram o brilho."),
     ("DE ONDE VEM A LUZ", (bh.c_rosto, SEM_SELO), ((30, 25, 60), (8, 5, 25)),
      "Essa luz vem do seu metabolismo: reações químicas dentro das células soltam pontinhos de luz. E onde ela é mais forte? Na testa e nas bochechas. Os cientistas acham que é porque o rosto toma mais sol."),
     ("MUDA COM A HORA", (bh.c_relogio, SEM_SELO), ((35, 30, 70), (8, 5, 25)),
      "E o brilho segue o relógio do corpo. Ele é mais fraco por volta das dez da manhã, e mais forte lá pelas quatro da tarde."),
     ],
    (1000, "VEZES MAIS FRACA DO QUE O OLHO VÊ", (bh.c_mil, SEM_SELO),
     "Só que essa luz é mil vezes mais fraca do que o olho humano consegue enxergar. Por isso ninguém nunca percebeu. A gente é um vaga-lume que não sabe que é vaga-lume. Mas se o seu corpo te engana com a luz, espera até ver o que os seus olhos fazem.",
     dict(sufixo="x")),
    "#8 Você brilha no escuro",
)

CENAS += item(7, "SEUS OLHOS VEEM AO CONTRÁRIO", "e o cérebro desvira", OLHO,
    ((oi.g_olho, (330, 1420)), "Número sete: neste exato momento, a imagem que chega no fundo dos seus olhos está de cabeça pra baixo. E você nunca percebeu."),
    [("A LENTE DO OLHO", (oi.c_lente, SEM_SELO), None,
      "O olho funciona como uma câmera antiga. A lente cruza os raios de luz, e a imagem chega invertida lá no fundo, na retina. Quem desvira tudo é o cérebro, sem você nem perceber."),
     ("ÓCULOS LOUCOS", (oi.c_oculos, SEM_SELO), ((40, 80, 60), (10, 25, 18)),
      "Em mil oitocentos e noventa e seis, um psicólogo americano resolveu testar isso. Ele usou óculos que deixavam o mundo de ponta-cabeça. No começo, ficou tonto e perdido. Mas dias depois, o cérebro se adaptou."),
     ("PONTO CEGO", (oi.c_ponto, SEM_SELO), ((80, 25, 40), (20, 5, 10)),
      "E cada olho tem um ponto cego: o lugar onde o nervo sai do olho, e onde não existe nenhum sensor de luz. O cérebro tapa esse buraco inventando a imagem com o que tem em volta."),
     ],
    (3, "PULOS DO OLHO POR SEGUNDO", v_sacada,
     "E o mais estranho: seus olhos dão uns três pulinhos por segundo, de um ponto pro outro. E durante cada pulo, o cérebro desliga a visão. É por isso que você não consegue ver os próprios olhos se mexendo no espelho. Testa depois! Mas o próximo segredo não para nunca, nem quando você dorme.",
     dict()),
    "#7 Seus olhos veem ao contrário",
)

CENAS += item(6, "O CORAÇÃO", "o motor que nunca para", CORACAO,
    (co.g_cor, "Número seis: o coração. Ele começou a bater quando você ainda era um embrião de poucas semanas, e desde então nunca tirou uma folga."),
    [("DO TAMANHO DO SEU PUNHO", co.c_punho, ((150, 70, 90), (60, 20, 40)),
      "Ele tem mais ou menos o tamanho da sua mão fechada e pesa uns trezentos gramas. Mesmo assim, bate umas cem mil vezes por dia. Numa vida inteira, passa de dois bilhões e meio de batidas."),
     ("7 MIL LITROS POR DIA", co.c_litros, ((90, 20, 40), (40, 8, 20)),
      "E a cada dia, ele empurra uns sete mil litros de sangue. Dá pra encher várias caixas de água, todo santo dia, sem você pedir nada."),
     ("ELETRICIDADE PRÓPRIA", co.c_eletrico, ((40, 10, 60), (15, 5, 30)),
      "E ele tem eletricidade própria: um grupinho de células dá a faísca de cada batida, sem depender do cérebro. Por isso, num transplante, o coração volta a bater no peito de outra pessoa."),
     ],
    (100, "DE VASOS SANGUÍNEOS", co.c_vasos,
     "Esse sangue corre por uma rede de vasos que, esticada, teria uns cem mil quilômetros. Dá mais de duas voltas na Terra. E sabe aquele som de tum-tá? Não é o músculo batendo. É o barulho das válvulas do coração se fechando. Mas o próximo órgão gasta energia como nenhum outro.",
     dict(sufixo=" mil km")),
    "#6 O coração que nunca para",
)

CENAS += item(5, "O CÉREBRO", "não sente dor", CEREBRO,
    (ce.g_cer, "Número cinco: o seu cérebro. Ele sente a dor do corpo inteiro, mas ele mesmo não sente dor nenhuma."),
    [("SEM SENSOR DE DOR", ce.c_dor, ((70, 30, 50), (30, 10, 20)),
      "O tecido do cérebro não tem sensores de dor. Por isso, algumas cirurgias são feitas com o paciente acordado, conversando com o médico. E a dor de cabeça? Ela vem das membranas e dos vasos em volta, não do cérebro."),
     ("2% DO PESO, 20% DA ENERGIA", ce.c_energia, ((30, 70, 60), (10, 30, 25)),
      "Ele pesa só uns dois por cento do corpo, mas gasta uns vinte por cento de toda a energia que você consome. Pensar dá trabalho de verdade."),
     ("VOCÊ USA TUDO", ce.c_mito, ((20, 50, 100), (8, 20, 50)),
      "E aquela história de que a gente só usa dez por cento do cérebro é mito. Os exames mostram que praticamente todas as áreas trabalham ao longo do dia."),
     ],
    (86, "DE NEURÔNIOS", ce.c_neuronios,
     "São uns oitenta e seis bilhões de neurônios. E quando você dorme, o cérebro faz faxina: em camundongos, os espaços entre as células aumentam e um líquido lava os resíduos do dia. Mas o próximo segredo é sobre uma coisa que você perdeu no caminho.",
     dict(sufixo=" bi")),
    "#5 O cérebro não sente dor",
)

CENAS += [dict(tipo="cta", titulo="CHEGAMOS NA METADE!", subtitulo="Se inscreve no canal",
               fala="Chegamos na metade! Se você está curtindo, se inscreve no canal, que a Maia posta curiosidade todo dia. Agora, o top quatro.")]

CENAS += item(4, "VOCÊ JÁ TEVE 300 OSSOS", "e hoje tem 206", OSSO,
    (os_.c_bebe, "Número quatro: quando você nasceu, tinha uns trezentos ossos. Hoje, se você é adulto, tem duzentos e seis. Pra onde foram os outros?"),
    [("VIRARAM UM SÓ", os_.c_fundem, ((60, 80, 140), (25, 35, 80)),
      "Eles não sumiram, eles se juntaram. Muitos ossos de bebê ainda são pedacinhos separados, em parte de cartilagem, e vão se fundindo. É por isso que bebê tem moleira, a parte mole no alto da cabeça, que fecha nos primeiros anos de vida."),
     ("MAIS DA METADE NAS MÃOS E PÉS", os_.c_maos, ((150, 100, 60), (70, 40, 25)),
      "E mais da metade dos seus ossos fica nas mãos e nos pés: são cento e seis, só ali."),
     ("O MENOR OSSO", os_.c_estribo, ((90, 70, 160), (35, 25, 80)),
      "O menor de todos fica dentro da orelha: o estribo, com uns três milímetros. E tem um osso no pescoço, o hioide, que não encosta em nenhum outro osso. Ele fica pendurado só por músculos e ligamentos, segurando a língua."),
     ],
    (1, "MAIS ALTO DE MANHÃ", v_altura,
     "E o mais bizarro: você fica até um centímetro mais alto de manhã. Durante o dia, o peso do corpo amassa os discos entre as vértebras. À noite, deitado, eles se recuperam. Mas o próximo é ainda mais louco: esses ossos estão sendo trocados agora mesmo.",
     dict(sufixo=" cm")),
    "#4 Você já teve 300 ossos",
)

CENAS += item(3, "ESQUELETO NOVO", "a cada uns 10 anos", ESQ,
    (es.g_novo, "Número três: osso não é pedra. A cada uns dez anos, mais ou menos, você ganha um esqueleto quase todo novo."),
    [("OSSO VIVO", es.c_vivo, ((70, 30, 60), (25, 10, 25)),
      "Dentro dos ossos, duas equipes de células trabalham sem parar. Uma cava o osso velho, e a outra tapa o buraco com osso novo. E a equipe que cava usa ácido pra dissolver o osso."),
     ("~10% POR ANO", es.c_reforma, ((40, 60, 100), (15, 20, 40)),
      "Num adulto, uns dez por cento do esqueleto são trocados por ano. É como reformar a casa inteira, um cômodo de cada vez, sem nunca sair dela."),
     ("COFRE DE CÁLCIO", os_.c_adulto, ((30, 40, 80), (10, 15, 40)),
      "E o esqueleto também é um cofre: guarda uns noventa e nove por cento do cálcio do corpo. Quando falta cálcio no sangue, o corpo saca um pouco dos ossos."),
     ],
    (1, "DE OSSO POR MÊS NO ESPAÇO", es.c_espaco,
     "E sem gravidade, essa reforma desanda: no espaço, astronautas perdem cerca de um por cento de massa óssea por mês. Por isso eles fazem umas duas horas de exercício por dia na estação espacial. Mas dentro desses mesmos ossos funciona uma fábrica absurda.",
     dict(prefixo="-", sufixo="%")),
    "#3 Um esqueleto novo a cada 10 anos",
)

CENAS += item(2, "A FÁBRICA DE SANGUE", "dentro dos seus ossos", SANGUE,
    ((fs.g_fabrica, SEM_SELO), "Número dois: dentro dos seus ossos tem uma fábrica que produz uns dois milhões de células de sangue novas. Por segundo."),
    [("NO TUTANO", (fs.c_tutano, SEM_SELO), ((110, 30, 50), (30, 5, 15)),
      "Elas nascem no tutano, a medula óssea. No bebê, quase todos os ossos fabricam sangue. No adulto, a produção fica mais em ossos como a bacia, o esterno, as costelas e as vértebras."),
     ("SEM NÚCLEO", (fs.c_nucleo, SEM_SELO), ((60, 20, 80), (15, 5, 25)),
      "Antes de sair pro sangue, a hemácia faz uma coisa radical: joga fora o próprio núcleo, com o DNA, pra sobrar mais espaço pro oxigênio. Sem núcleo, ela não se conserta, e vive só uns cento e vinte dias."),
     ("8 EM CADA 10", (fs.c_oito, SEM_SELO), ((100, 15, 35), (25, 3, 10)),
      "Por isso a fábrica não pode parar. E de cada dez células do seu corpo, umas oito são essas hemácias. Em número, você é quase só sangue."),
     ],
    (2, "DE CÉLULAS NOVAS POR SEGUNDO", (fs.g_fabrica, SEM_SELO),
     "Dois milhões por segundo dá mais de cento e setenta bilhões de células novas por dia. E agora, o número um. Ele aconteceu com você antes mesmo de você nascer.",
     dict(sufixo=" mi")),
    "#2 A fábrica de sangue nos ossos",
)

CENAS += item(1, "VOCÊ JÁ TEVE RABO", "com ossinhos e tudo", RABO,
    ((re_.g_rabo, (330, 1500)), "Número um: você já teve rabo. Com ossinhos e tudo. E não é jeito de falar."),
    [("NA BARRIGA DA MÃE", (re_.c_feijao, SEM_SELO), ((60, 25, 70), (15, 5, 25)),
      "Foi na barriga da sua mãe, quando você tinha menos de um centímetro, menor que um feijão. Todo embrião humano, lá pela quarta ou quinta semana, tem um rabinho com vértebras."),
     ("O RABO SOME", (re_.c_coccix, SEM_SELO), ((20, 40, 80), (5, 10, 30)),
      "Lá pela oitava semana, o rabo some. As células da ponta morrem de propósito, e sobra só o cóccix, uns ossinhos fundidos no fim da coluna. E ele não é inútil: vários músculos se prendem ali."),
     ("O CULPADO", (re_.c_gene, SEM_SELO), ((25, 25, 70), (5, 5, 20)),
      "Em dois mil e vinte e quatro, cientistas acharam o culpado: um gene saltador, um pedacinho de DNA que pulou pra dentro de um gene ligado ao rabo, nos nossos ancestrais, há uns vinte e cinco milhões de anos. Desde então, os grandes macacos e a gente nascem sem cauda."),
     ],
    (25, "DE ANOS SEM RABO", re_.c_cta,
     "E de vez em quando, muito raramente, nasce um bebê com um rabinho de verdade, feito de pele, gordura e músculo, que os médicos tiram numa cirurgia simples. Por isso, esse é o segredo mais louco do seu corpo.",
     dict(sufixo=" mi")),
    "#1 Você já teve rabo",
)

CENAS += [
    dict(tipo="cta", titulo="QUAL TE CHOCOU MAIS?", subtitulo="Comenta o seu top 1", capitulo="Fechamento",
         fala="E aí, qual desses segredos te deixou mais chocado? Comenta o seu top um. Se inscreve no canal, que a Maia posta curiosidade todo dia, e domingo que vem tem outro vídeo longo!"),
]

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--folha":
        ini = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        tot, durs = folha(CENAS, sys.argv[2], inicio=ini, n=12)
        print("total", round(tot, 1), "s", durs)
    else:
        tot, caps = render_longo(CENAS, sys.argv[1] if len(sys.argv) > 1 else "longo.mp4")
        print("duração:", round(tot, 1))
        for s, txt in caps:
            print(f"{int(s // 60):02d}:{int(s % 60):02d} {txt}")
