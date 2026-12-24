"""Gatinhos matemáticos: figurinhas originais, desenhadas aqui do zero (nenhuma foto, desenho ou meme de terceiros). O pacotes.py importa este arquivo."""
import math
import motor as K
from classicas import fib_quadrados
T, L, C, G, pol, suave = K.T, K.L, K.C, K.G, K.pol, K.suave
AM, AG, CO, LI, VE, BR, RX, MED = K.AM, K.AG, K.CO, K.LI, K.VE, K.BR, K.RX, K.MED
pi, sen, cos = math.pi, math.sin, math.cos
# pelo: (cor, sombra e listras, focinho)
LARANJA, CINZA, SIAMES, BRANCO, NOITE = ("#F2994A", "#CF6C22", "#FFE3C4"), ("#A3ABC0", "#737D99", "#E9ECF4"), ("#F0DFC4", "#7A5746", "#FFF6E6"), ("#F7F3EC", "#D8CDBD", "#FFFFFF"), ("#6E6296", "#4B4170", "#CFC6EC")
ROSA = "#F58FA0"
PI = '<tspan font-family="DejaVu Sans" font-weight="700">π</tspan>'

def em(s, x, y, k=1, giro=0): return G(s, f'transform="translate({x:.2f} {y:.2f}) rotate({giro:.2f}) scale({k:.4f})"')
def P(d, cor, borda=RX, larg=5): return f'<path d="{d}" fill="{cor}" stroke="{borda}" stroke-width="{larg}" stroke-linejoin="round" stroke-linecap="round"/>'
def elipse(x, y, a, b, cor, borda="none", larg=0): return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{a:.2f}" ry="{b:.2f}" fill="{cor}" stroke="{borda}" stroke-width="{larg}"/>'
def ret(x, y, w, h, cor, rx=0, borda="none", larg=0): return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx}" fill="{cor}" stroke="{borda}" stroke-width="{larg}"/>'
def pisca(t, quando): return 1 - math.exp(-((t - quando) / .09) ** 2)  # 1 aberto, 0 fechado

ORELHA = ((-76, -14), (-68, -98), (-14, -62))  # triângulo da orelha esquerda, em volta do centro da cabeça
def cabeca(pelo, olhos="abertos", olhar=(0, 0), abre=1, iris=VE):
    """Cabeça de frente, com uns 160 de largura, centrada em (0, 0)."""
    cor, sombra, claro = pelo; ponta = sombra if pelo is SIAMES else cor; s = ""
    for l in (1, -1):
        o = [(l * x, y) for x, y in ORELHA]; m = [sum(p[i] for p in o) / 3 for i in (0, 1)]
        s += L(o, RX, 15, RX, True) + L(o, ponta, 6, ponta, True) + L([(m[0] + .5 * (x - m[0]), m[1] + 2 + .5 * (y - m[1])) for x, y in o], ROSA, 4, ROSA, True)
    s += P("M0 -70C52 -70 84 -40 84 0C84 42 48 66 0 66C-48 66 -84 42 -84 0C-84 -40 -52 -70 0 -70Z", cor)
    if pelo is SIAMES: s += elipse(0, 18, 50, 42, sombra)
    elif pelo is not BRANCO: s += "".join(P(d, "none", sombra, 8) for d in ("M0 -62V-36", "M-20 -60V-42", "M20 -60V-42", "M-78 2H-62", "M78 2H62", "M-74 20H-60", "M74 20H60"))
    s += elipse(-13, 31, 19, 15, claro) + elipse(13, 31, 19, 15, claro)
    for l in (1, -1):
        x = l * 34
        if olhos == "fechados" or abre < .2: s += P(f"M{x - 15} 0Q{x} 13 {x + 15} 0", "none", RX, 6)
        elif olhos == "felizes": s += P(f"M{x - 15} 6Q{x} -14 {x + 15} 6", "none", RX, 7)
        else: s += elipse(x, -2, 18, 20 * abre, iris, RX, 5) + elipse(x + olhar[0], -2 + olhar[1], 10, 13 * abre, RX) + C(x + olhar[0] + 4, -7 + olhar[1], 4 * abre, "#FFF")
        s += "".join(P(f"M{l * 44} {y}L{l * 98} {y + d}", "none", BR, 3.5) for y, d in ((25, -7), (33, 3), (41, 13)))
    return s + P("M-9 17H9L0 27Z", ROSA, RX, 3) + P("M0 27V33M0 33Q-10 45 -20 35M0 33Q10 45 20 35", "none", RX, 4.5)

def sentado(pelo, cauda="", cab=(0, 0, 0), **k):
    """Gato sentado de frente; os pés ficam em y = 176. `cab`: deslocamento e giro da cabeça."""
    cor, sombra, claro = pelo
    s = cauda + P("M-44 40C-70 84 -84 140 -72 176H72C84 140 70 84 44 40C32 8 -32 8 -44 40Z", cor) + elipse(0, 104, 32, 46, claro)
    s += "".join(P(f"M{x - 24} 178C{x - 26} 150 {x + 26} 150 {x + 24} 178Z", sombra if pelo is SIAMES else cor) + L([(x - 7, 166), (x - 7, 176)], RX, 3.5) + L([(x + 7, 166), (x + 7, 176)], RX, 3.5) for x in (-32, 32))
    return s + em(cabeca(pelo, **k), cab[0], cab[1], 1, cab[2])
def costas(pelo):
    """Gato sentado de costas, para a cauda aparecer inteira."""
    cor, sombra, _ = pelo; s = P("M-44 36C-74 84 -88 140 -74 178H74C88 140 74 84 44 36Z", cor)
    for l in (1, -1): s += L([(l * x, y) for x, y in ORELHA], RX, 15, RX, True) + L([(l * x, y) for x, y in ORELHA], cor, 6, cor, True)
    return s + P("M0 -70C52 -70 84 -40 84 0C84 42 48 66 0 66C-48 66 -84 42 -84 0C-84 -40 -52 -70 0 -70Z", cor) + "".join(P(d, "none", sombra, 9) for d in ("M0 -60V-20", "M-24 -56V-28", "M24 -56V-28", "M-26 92Q0 104 26 92", "M-34 118Q0 132 34 118", "M-36 146Q0 160 36 146"))
def coracao(x, y, k, cor): return em(P("M0 26C-34 4 -30 -24 -12 -24C-4 -24 0 -16 0 -12C0 -16 4 -24 12 -24C30 -24 34 4 0 26Z", cor, BR, 4), x, y, k)

# ------------------------------------------------------------------ figurinhas
def espiral():
    """Quadrados de Fibonacci (1, 1, 2, 3, 5, 8, 13) e o quarto de círculo de cada um, do maior para o menor."""
    e, r = 440 / 21, []
    for x, y, l, k in fib_quadrados():
        X, Y, S = 36 + e * x, 40 + e * y, e * l; cx, cy = [(X, Y + S), (X + S, Y + S), (X + S, Y), (X, Y)][k]
        r.append((X, Y, S, cx, cy, [pol(cx, cy, S, 90 * k + 90 * j / 24) for j in range(25)]))
    return r
def soneca(t):
    q = espiral(); cor, sombra, _ = LARANJA; arco = [p for *_, a in q for p in a[::-1]] if math.dist(q[0][5][0], q[1][5][-1]) < 1 else [p for *_, a in q for p in a]
    s = "".join(L([(cx, cy)] + a, cor, 2, cor, True) for *_, cx, cy, a in q)
    s += "".join(ret(X, Y, S, S, "none", 0, LI, 5) for X, Y, S, *_ in q) + L(arco, RX, 22) + L(arco, cor, 13)
    for _, _, S, cx, cy, a in q[:3]:  # listras do lombo, viradas para o centro de cada arco
        s += "".join(L([a[i], (a[i][0] + (cx - a[i][0]) * .24, a[i][1] + (cy - a[i][1]) * .24)], sombra, 9) for i in (6, 12, 18))
    X, Y, S, *_ = q[4]; s += em(cabeca(LARANJA, "fechados"), X + S * .5, Y + S * .5, .74 * (1 + .025 * sen(2 * pi * t / 3.2)), -8)
    for i in range(3): u = (t / 3.2 + i / 3) % 1; s += G(T("Z", 0, 30 + 26 * u, BR, 0, 999), f'transform="translate({404 + 26 * u:.1f} {150 - 96 * u:.1f})" opacity="{min(1, 5 * u, 4 * (1 - u)):.2f}"')
    return s + T("SONECA", 392, 82, AM) + T("DE FIBONACCI", 456, 60)

def liquido(t):
    t = (t + 2) % 4
    h = 46 + 104 * suave(min(t, 4 - t) / 1.5); base, r = 312, 88; topo = base - h; cor, sombra, claro = CINZA
    s = elipse(256, 92, r, 20, "#FFFFFF22", AG, 7) + P(f"M{256 - r} {topo:.1f}V{base}A{r} 22 0 0 0 {256 + r} {base}V{topo:.1f}Z", cor, "none", 0)
    s += "".join(P(f"M{256 + l * r} {y:.1f}Q{256 + l * 52} {y + 9:.1f} {256 + l * 46} {y + 3:.1f}", "none", sombra, 8) for l in (1, -1) for y in (base - 30, base - 62, base - 94) if y > topo + 24)
    s += elipse(256, topo, r, 20, cor) + em(cabeca(CINZA, olhar=(0, 0), abre=pisca(t, .8), iris=AM), 256, topo - 34, .92)
    s += P(f"M{256 - r - 4} 92V{base}A{r + 4} 24 0 0 0 {256 + r + 4} {base}V92", "none", AG, 8) + P("M184 130V250", "none", "#FFFFFF88", 7)
    s += L([(392, topo), (392, base)], AM, 7) + L([(378, topo), (406, topo)], AM, 7) + L([(378, base), (406, base)], AM, 7) + T("h", (topo + base) / 2 + 16, 50, AM, 432, 999)
    return s + T("GATO É LÍQUIDO", 398, 60) + T(f'V = {PI}r²h', 468, 74, AM)

ONDA = (26, 116, 2.4)  # amplitude, comprimento e período da cauda
def cauda_onda(x, t): A, comp, per = ONDA; return 226 + A * sen(2 * pi * ((x - 150) / comp - t / per))
def senoide(t):
    cor, sombra, _ = LARANJA; c = [(x, cauda_onda(x, t)) for x in range(150, 473, 4)]
    s = L([(150, 226), (478, 226)], LI, 4) + L(c, RX, 40) + L(c, cor, 30) + "".join(L([(x, cauda_onda(x, t) - 11), (x, cauda_onda(x, t) + 11)], sombra, 10) for x in range(262, 470, 38))
    return s + em(costas(LARANJA), 134, 136, 1) + T("DE BOA", 392, 88, AM) + T("NA MINHA ONDA", 458, 58)

def copo(u): return 276 + 166 * u, 160 + 170 * u * u  # posição do copo na queda, u de 0 a 1: x cresce por igual, y com o quadrado
def parabola(t):
    """O gato abaixa a cabeça e empurra o copo com ela; o copo começa a cair em t = 0,9."""
    u = min(1, max(0, (t - .9) / 1.1)); fora = t > 2.9; rabo = "M-56 160C-108 168 -118 124 -98 96"
    v = suave((t - .25) / .6) * (1 - suave((t - 1.3) / .7)); empurra = suave((t - .82) / .3) * (1 - suave((t - 1.3) / .7))
    s = ret(36, 188, 262, 18, "#A8683C", 5) + ret(60, 204, 18, 142, "#8A5230") + ret(252, 204, 18, 142, "#8A5230")
    gato = sentado(NOITE, P(rabo, "none", RX, 30) + P(rabo, "none", NOITE[0], 20), (42 * v + 16 * empurra, 62 * v, 14 * v), olhar=(6, 1 + 6 * u * (1 - suave((t - 2.6) / .3))), iris=AM, abre=pisca(t, 2.6))
    s += f'<g transform="rotate({9 * v:.2f} 160 188)">{em(gato, 160, 78, .63)}</g>' + "".join(C(*copo(i / 9), 5, AM) for i in range(1, 10) if i / 9 <= u)
    x, y = copo(0 if fora else u); g = 0 if fora else 100 * u; a = suave((t - 2.9) / .3) if fora else 1
    if not (2.6 < t < 2.9): s += G(em(P("M-18 -26H18L13 24H-13Z", "#BFEAF2", AG, 6) + P("M-15 -6H15L12 20H-12Z", AG, "none", 0), x, y, 1, g), f'opacity="{a:.2f}"')
    return s + T("NÃO FUI EU,", 402, 72) + T("FOI A PARÁBOLA", 466, 60, AM)

def laco(b): d = 1 + sen(b) ** 2; return 256 + 212 * cos(b) / d, 158 + 300 * sen(b) * cos(b) / d
def amor(t):
    p = [laco(2 * pi * j / 160) for j in range(161)]; a = 2 * pi * t / 3.2; s = L(p, CO, 26)
    s += "".join(L([laco(a - .05 * j), laco(a - .05 * (j + 1))], AM, 18 - .7 * j) for j in range(20, -1, -1))
    s += em(cabeca(LARANJA, "felizes"), 128, 164, .74, 5) + em(cabeca(SIAMES, "felizes"), 384, 164, .74, -5) + coracao(256, 62 - 8 * abs(sen(2 * pi * t / 1.6)), 1.25, CO)
    return s + T("TE AMO", 372, 92) + T("AO INFINITO", 444, 68, AM)

def orelhas(t):
    t = (t + 1.6) % 3.2; s = em(cabeca(BRANCO, abre=pisca(t, .3), iris=AG), 256, 208, 1.62)
    for l in (1, -1):
        o = [(256 + 1.62 * l * x, 208 + 1.62 * y) for x, y in ORELHA]; s += L(o, MED, 10, BR, True)
        for i, cor in enumerate((CO, AM, AG)):  # um arco em cada canto do triângulo
            v = suave((t - .2 - .4 * i) / .35) * (1 - suave((t - 2.8) / .3)); p, a, b = o[i], o[i - 1], o[(i + 1) % 3]
            g0, g1 = [math.atan2(q[1] - p[1], q[0] - p[0]) for q in (a, b)]; d = (g1 - g0 + pi) % (2 * pi) - pi
            if v > .02: s += L([p] + [(p[0] + 34 * v * cos(g0 + d * j / 12), p[1] + 34 * v * sen(g0 + d * j / 12)) for j in range(13)], cor, 1, cor, True)
        s += L(o, MED, 8, "none", True)
    return s + T("CADA ORELHA:", 398, 60) + T("180° DE FOFURA", 462, 60, AM)

def petisco(t):
    s = em(sentado(SIAMES, P("M58 168C122 172 124 118 104 92", "none", RX, 32) + P("M58 168C122 172 124 118 104 92", "none", SIAMES[1], 21), olhar=(0, -5 + 10 * suave(min(t % 2.4, 2.4 - t % 2.4) / .5)), iris=AG), 184, 128, 1.02)
    for i, (x, y) in enumerate(((314, 252), (362, 240), (410, 252))): s += T(PI, y - 5 * abs(sen(pi * (t / 1.2 + i / 3))), 58, AM, x, 999)
    s += P("M282 252H442L420 312H304Z", CO, BR, 5) + T("3,14", 298, 38, BR, 362, 999)
    return s + T("QUERO UM", 396, 74) + T(f"{PI} TISCO", 474, 88, AM)

def vidas(t):
    t = (t + 2) % 4
    p = suave((t - .9) / .5) * (1 - suave((t - 3.3) / .4)); s = em(sentado(CINZA, P("M56 164C118 172 124 124 108 96", "none", RX, 32) + P("M56 164C118 172 124 124 108 96", "none", CINZA[0], 21), abre=pisca(t, 1.0), iris=VE), 256, 164, .84)
    for i in range(7):
        x, y = pol(256, 206, 176, 180 - 30 * i); ultimo = i == 6
        s += G(coracao(x, y - (26 * p if ultimo else 0), 1.12, CO), f'opacity="{1 - p:.2f}"') if ultimo else coracao(x, y, 1.12, CO)
        if ultimo and p > .02: s += G(em(P("M0 26C-34 4 -30 -24 -12 -24C-4 -24 0 -16 0 -12C0 -16 4 -24 12 -24C30 -24 34 4 0 26Z", "none", LI, 4), x, y, 1.12), f'opacity="{p:.2f}"')
    return s + T("AINDA TENHO", 396, 66) + T("6/7 DAS VIDAS", 462, 62, AM)

PACOTE = ("Gatinhos matemáticos", "orelhas-de-gato", [
    ("soneca-de-fibonacci", soneca, 3.2, "Soneca de Fibonacci: um gato laranja dormindo enrolado na espiral dos quadrados 1, 1, 2, 3, 5, 8 e 13"),
    ("gato-liquido", liquido, 4.0, "Gato é líquido: um gato cinza ocupa um copo de volume V = πr²h"),
    ("na-minha-onda", senoide, 2.4, "De boa na minha onda: a cauda do gato faz uma senoide"),
    ("foi-a-parabola", parabola, 3.2, "Não fui eu, foi a parábola: o gato empurra o copo da mesa e ele cai em uma parábola"),
    ("te-amo-ao-infinito", amor, 3.2, "Te amo ao infinito: dois gatos dentro do símbolo do infinito"),
    ("orelhas-de-gato", orelhas, 3.2, "Cada orelha: 180° de fofura, a soma dos ângulos internos de um triângulo"),
    ("pi-tisco", petisco, 2.4, "Quero um πtisco: um gato siamês ao lado de um pote com a letra pi e o número 3,14"),
    ("sete-vidas", vidas, 4.0, "Ainda tenho 6/7 das vidas: um dos sete corações do gato se apaga"),
])
