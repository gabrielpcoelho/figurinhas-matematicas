"""Pacotes de Natal, de Ano-Novo, de fractais, de física, do Pará e de Santarém, mais a lista de todos os pacotes."""
import base64, io, math
import numpy as np
from PIL import Image
import classicas, gatinhos, motor as K
T, L, C, G, pol, seta, suave = K.T, K.L, K.C, K.G, K.pol, K.seta, K.suave
AM, AG, CO, LI, VE, BR, RX, MED = K.AM, K.AG, K.CO, K.LI, K.VE, K.BR, K.RX, K.MED
PINHO = "#1F8A5B"
pi = math.pi

def zoom(s, x, y, k): return G(s, f'transform="translate({x} {y}) scale({k:.3f}) translate({-x} {-y})"')
def estrela5(cx, cy, r, cor=AM): return L([pol(cx, cy, r if i % 2 == 0 else r * .45, 90 + 36 * i) for i in range(10)], cor, 6, cor, True)


def gorro():
    return (f'<path d="M196,92 C214,30 268,8 330,34 C304,42 306,66 316,92 Z" fill="{CO}"/>'
            f'<rect x="184" y="80" width="144" height="30" rx="15" fill="{BR}"/>' + C(336, 38, 18, BR))

def hohoho(t):
    p = 99 if t < 1.4 else (t - 1.4) / .5
    s = gorro()
    for i, x in enumerate((98, 256, 414)):
        u = suave((p - i) * 1.6)
        if u > 0: s += zoom(T("HO", 200, 78, [AM, AG, VE][i], x, 999), x, 172, u)
        if i and u > 0: s += C(x - 79, 173, 8, BR)
    u = suave((p - 3.3) * 1.6)
    if u > 0: s += zoom(T(f'= (HO)<tspan dy="-46" font-size="84" fill="{CO}">3</tspan>', 336, 124, BR, 256, 999), 256, 296, u)
    return s + T("FELIZ NATAL", 428, 72, AM)

def linhas_pascal(n):
    r = [[1]]
    while len(r) < n: r.append([1] + [a + b for a, b in zip(r[-1], r[-1][1:])] + [1])
    return r
def arvore(t):
    s = L([(256, 56), (74, 350), (438, 350)], PINHO, 26, PINHO, True) + f'<rect x="232" y="356" width="48" height="38" fill="#A8683C"/>'
    acesa = int(t / .4) % 8
    for i, linha in enumerate(linhas_pascal(6)):
        for j, v in enumerate(linha):
            x, y = 256 + 56 * (j - i / 2), 100 + 46 * i
            viva = acesa in (i, 6, 7)
            s += C(x, y, 24, (AM if v % 2 else CO) if viva else ("#C79A2E" if v % 2 else "#B8484F"), BR if viva else RX, 4) + T(str(v), y + 9, 26, RX, x, 40)
    return s + estrela5(256, 42, 30) + T("BOAS FESTAS", 450, 68, AM)

def estrela(t):
    cx, cy, r = 256, 206, 178
    v = [pol(cx, cy, r, 90 + 144 * i) for i in range(6)]
    u = 5 if t < 1.4 else min(5, (t - 1.4) / .5)
    k = int(u); pts = v[:k + 1]
    if k < 5: a, b, f = v[k], v[k + 1], u - k; pts.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
    if u >= 5:  # pronta: estrela cheia, sem as linhas de dentro
        ri = r * math.cos(math.radians(72)) / math.cos(math.radians(36))
        s = L([pol(cx, cy, r if i % 2 == 0 else ri, 90 + 36 * i) for i in range(10)], AM, 15, AM, True)
    else: s = L(pts, AM, 15) + C(*pts[-1], 19, CO)
    return s + T("NOITE FELIZ", 428, 72)

FRUTAS = [(38, 60, CO), (75, 105, VE), (110, 55, AM), (140, 110, CO), (165, 62, VE), (200, 100, AM), (228, 50, CO), (255, 112, VE),
          (285, 68, AM), (312, 112, CO), (340, 58, VE), (12, 108, AM), (62, 30, CO)]
PEDACOS = [1, 2, 3, 4, 0]  # sobra 1/2, 1/4, 1/8, 1/16 e volta ao inteiro
def panetone(t):
    cx, cy, r = 256, 178, 150; i = min(4, int(t / 1.0)); k = PEDACOS[i]; ant = PEDACOS[i - 1]
    u = suave((t - i) / .35) if i else 1
    ang = 360 * (2.0 ** -ant + (2.0 ** -k - 2.0 ** -ant) * u)
    s = C(cx, cy, r + 14, MED, BR, 8)
    if ang > 359.9: forma = C(cx, cy, r, "#fff"); borda = C(cx, cy, r - 7, "none", "#8A4B22", 14)
    else:
        arco = [pol(cx, cy, r, 90 - ang * j / 90) for j in range(91)]; forma = L([(cx, cy)] + arco, "none", 0, "#fff", True)
        borda = L([pol(cx, cy, r - 7, 90 - ang * j / 90) for j in range(91)], "#8A4B22", 14)
    massa = C(cx, cy, r, "#E8A853") + "".join(C(*pol(cx, cy, d, g), 12, c) for g, d, c in FRUTAS)
    s += f'<clipPath id="p">{forma}</clipPath>' + G(massa + borda, 'clip-path="url(#p)"')
    if k: s += T("RESTA", 176, 34, BR, 186, 999) + T(f"1/{2**k}", 240, 66, AM, 186, 999)
    return s + T("SÓ MAIS UM PEDACINHO", 392, 50) + T("DE PANETONE", 448, 62, AM)

SORTEIOS = [(2, 1, 4, 0, 3), (1, 3, 0, 2, 4), (3, 2, 0, 4, 1)]  # quem cada um tirou: dois com alguém tirando a si mesmo e um certo
def amigo(t):
    cx, cy, r = 256, 192, 122; q = SORTEIOS[min(2, int(t / 1.3))]; P = [pol(cx, cy, r, 90 + 72 * i) for i in range(5)]; s = ""
    for i, j in enumerate(q):
        if i == j:
            c = pol(cx, cy, r + 40, 90 + 72 * i); s += C(*c, 27, "none", CO, 9)
        else:
            (x0, y0), (x1, y1) = P[i], P[j]; d = math.dist(P[i], P[j]); f = 36 / d
            nx, ny = (y1 - y0) / d * 9, -(x1 - x0) / d * 9
            s += seta(x0 + (x1 - x0) * f + nx, y0 + (y1 - y0) * f + ny, x1 - (x1 - x0) * f + nx, y1 - (y1 - y0) * f + ny, LI, 7, 22)
    for i, (x, y) in enumerate(P):
        cor = CO if q[i] == i else VE
        s += C(x, y, 32, cor, RX, 4) + C(x, y - 8, 9, RX) + f'<path d="M{x-17:.1f},{y+19:.1f}A17,17 0 0 1 {x+17:.1f},{y+19:.1f}Z" fill="{RX}"/>'
    return s + T("AMIGO SECRETO:", 390, 56) + T("63% DE DAR RUIM", 448, 60, AM)

def koch(n, u=1, cx=256, cy=186, r=162):
    """Floco de Koch com n etapas completas; a última cresce de 0 a u."""
    p = [pol(cx, cy, r, 90 - 120 * i) for i in range(3)]
    for e in range(n):
        h = u if e == n - 1 else 1; novo = []
        for (x0, y0), (x1, y1) in zip(p, p[1:] + p[:1]):
            dx, dy = (x1 - x0) / 3, (y1 - y0) / 3; alt = math.sqrt(3) / 2 * h
            novo += [(x0, y0), (x0 + dx, y0 + dy), (x0 + 1.5 * dx + dy * alt, y0 + 1.5 * dy - dx * alt), (x0 + 2 * dx, y0 + 2 * dy)]
        p = novo
    return p
def floco(t):
    if t < 1.4: p = koch(4)
    else:
        q = min(3.999, (t - 1.4) / .8); p = koch(int(q) + 1, suave((q - int(q)) * 1.5))
    return L(p, AG, 7, MED, True) + T("ALEGRIA SEM FIM", 424, 60, AM)

def ano(t):
    s = ""
    for x, y, r, cor, f in ((104, 112, 74, CO, 0), (256, 84, 66, AG, .37), (408, 112, 74, VE, .7)):
        u = (t / 2.4 + f + .55) % 1; a = 1 - suave((u - .6) / .4); fim = r * suave(u * 1.7); ini = r * suave((u - .25) * 1.5) * .8
        s += G("".join(L([pol(x, y, ini + 8, g), pol(x, y, fim + 9, g)], cor, 9) for g in range(0, 360, 30)), f'opacity="{a:.3f}"')
    return s + T("FELIZ", 244, 70) + T("2027", 372, 164, AM) + T("UM ANO PRIMO", 432, 58)

def contagem(t):
    cx, cy, r = 256, 186, 146; s = C(cx, cy, r, MED, LI, 12)
    if t < 1.4: return s + L([pol(cx, cy, r, g) for g in range(0, 361, 4)], AM, 18) + T("2027", 222, 112, AM, cx, 250) + T("FELIZ ANO NOVO", 424, 60)
    u = min(4.999, t - 1.4); n = 5 - int(u); f = u - int(u)
    s += L([pol(cx, cy, r, 90 - 360 * (1 - f) * j / 60) for j in range(61)], AG, 18)
    return s + zoom(T(str(n), 252, 190, BR, cx, 999), cx, cy, 1.15 - .3 * f) + T("FELIZ ANO NOVO", 424, 60)

def volta(t):
    cx, cy, rx, ry = 256, 172, 196, 88; a = 2 * pi * t / 4
    q = lambda b: (cx + rx * math.cos(b), cy - ry * math.sin(b))
    orb = L([q(2 * pi * j / 90) for j in range(91)], LI, 5)
    cauda = "".join(L([q(a - .055 * j), q(a - .055 * (j + 1))], AG, 13 - .5 * j, extra=f'opacity="{1 - j / 22:.2f}"') for j in range(22))
    x, y = q(a); terra = C(x, y, 26, "#2F7FD6", BR, 5) + C(x - 7, y - 6, 9, VE) + C(x + 9, y + 7, 7, VE)
    sol = "".join(L([pol(cx, cy, 66, g), pol(cx, cy, 84, g)], AM, 9) for g in range(0, 360, 30)) + C(cx, cy, 54, AM)
    s = orb + (cauda + terra + sol if math.sin(a) > 0 else sol + cauda + terra)
    return s + T("MAIS UMA VOLTA", 350, 58) + T("COMPLETA!", 424, 80, AM)

def sinais(t):
    k = .5 - .5 * math.cos(2 * pi * t / 3.2); s = ""
    for y, cor, nome, z in ((130, CO, "PROBLEMAS", 1 - .5 * k), (234, VE, "SOLUÇÕES", .82 + .18 * k)):
        s += C(82, y, 46, cor) + L([(58, y), (106, y)], RX, 14) + (L([(82, y - 24), (82, y + 24)], RX, 14) if cor == VE else "")
        s += zoom(T(nome, y + 20, 58, cor, 312, 330), 147, y, z)
    return s + T("FELIZ ANO NOVO", 332, 60, AM)

def ondas(t):
    x0, P, cy, A = 36, 440 / 7, 262, 24
    p = 7 if t < 1.28 else min(7, (t - 1.28) / .56)
    n = min(6, int(p)); f = p - n; n = 7 if p >= 7 else n
    s = L([(x0 + j * 2, cy + A * math.cos(2 * pi * j * 2 / P)) for j in range(221)], AG, 13)
    s += C(x0 + P * p, cy + A - 24 - 4 * 66 * f * (1 - f), 17, AM)
    return s + T(str(n), 170, 150, BR, 256, 999) + T("PULEI AS", 366, 60) + T("7 ONDAS", 444, 88, AM)

def infinito(t):
    def q(b): d = 1 + math.sin(b) ** 2; return 256 + 208 * math.cos(b) / d, 138 + 260 * math.sin(b) * math.cos(b) / d
    s = L([q(2 * pi * j / 160) for j in range(161)], MED, 34) + L([q(2 * pi * j / 160) for j in range(161)], AG, 12); a = 2 * pi * t / 4
    s += "".join(L([q(a - .05 * j), q(a - .05 * (j + 1))], AM, 20 - .6 * j) for j in range(24, -1, -1)) + C(*q(a), 17, BR)
    return s + T("SAÚDE E PAZ", 326, 72) + T("TENDENDO AO INFINITO", 392, 50, AM)

def virgula(v): return f"{v:.1f}".replace(".", ",")
def juros(t):
    d = 365 if t < 1.6 else min(365, 365 * (t - 1.6) / 2.4)
    q = lambda k: (62 + 380 * k / 365, 262 - 212 * 1.01 ** k / 1.01 ** 365)
    s = L([(62, 40), (62, 268), (456, 268)], LI, 9)
    pts = [q(d * j / 80) for j in range(81)]
    s += L(pts + [(pts[-1][0], 262), (62, 262)], MED, 0, MED, True) + L(pts, AM, 14) + C(*pts[-1], 17, CO)
    s += T(f"DIA {round(d)}", 92, 42, BR, 190, 999) + T(f"{virgula(1.01 ** d)}×", 156, 62, VE, 190, 999)
    return s + T(f'1,01<tspan dy="-26" font-size="46" fill="{CO}">365</tspan><tspan dy="26"> ≈ 37,8</tspan>', 358, 78, BR) + T("1% MELHOR POR DIA", 428, 54, AM)

def brindes(t):
    cx, cy, r, n = 256, 176, 146, 10; P = [pol(cx, cy, r, 90 - 360 * i / n) for i in range(n)]; cores = [AM, AG, CO, LI, VE]
    m = 9 if t < 1.4 else min(9, int((t - 1.4) / .32)); feitos = sum(n - 1 - i for i in range(m))
    s = "".join(L([P[i], P[j]], cores[i % 5], 4) for i in range(m) for j in range(i + 1, n))
    s += "".join(C(*q, 18, AM if i < m or m == 9 else BR, RX, 4) for i, q in enumerate(P))
    return s + T(f"10 PESSOAS, {feitos} BRINDES", 394, 46) + T("TIM-TIM!", 468, 84, AM)

# ------------------------------------------------------------------ fractais
def salario(t):
    """Tapete de Sierpinski: cada etapa tira 1/9 do que resta."""
    q = 4 if t < 1.6 else min(4, (t - 1.6) / .8); x0, y0, lado = 118, 22, 276
    s = f'<rect x="{x0}" y="{y0}" width="{lado}" height="{lado}" fill="{AM}"/>'; cheios = [(0, 0)]
    for e in range(4):
        u = suave((q - e) * 2)
        if u <= 0: break
        m = lado / 3 ** (e + 1); meio = m * (1 - u) / 2
        s += f'<path fill="{RX}" d="' + "".join(f"M{x0+(3*i+1)*m+meio:.2f},{y0+(3*j+1)*m+meio:.2f}h{m*u:.2f}v{m*u:.2f}h{-m*u:.2f}Z" for i, j in cheios) + '"/>'
        cheios = tapete(cheios)
    n = min(4, math.ceil(q - 1e-9))
    return s + T(f"RESTA {round(100 * (8 / 9) ** n)}%", 352, 58, VE) + T("MEU SALÁRIO", 410, 58) + T("NO FIM DO MÊS", 468, 58, AM)
def tapete(cheios): return [(3 * i + a, 3 * j + b) for i, j in cheios for a in range(3) for b in range(3) if (a, b) != (1, 1)]

def hilbert(n):
    """Curva de Hilbert: visita as 4^n casas uma vez, do canto de baixo à esquerda ao de baixo à direita."""
    if n == 0: return [(0, 0)]
    h = hilbert(n - 1); m = 2 ** (n - 1)
    return [(y, x) for x, y in h] + [(x, y + m) for x, y in h] + [(x + m, y + m) for x, y in h] + [(2 * m - 1 - y, m - 1 - x) for x, y in h]
def atalho(t):
    P = [(256 + (x - 7.5) * 21, 340 - y * 21) for x, y in hilbert(4)]; f = 255 if t < 1.4 else min(255, 255 * (t - 1.4) / 3)
    k = int(f); pts = P[:k + 1]
    if k < 255: a, b = P[k], P[k + 1]; pts.append((a[0] + (b[0] - a[0]) * (f - k), a[1] + (b[1] - a[1]) * (f - k)))
    s = L(P, MED, 9) + L(pts, AG, 9) + C(*P[0], 15, VE, RX, 4) + C(*P[-1], 15, CO, RX, 4) + C(*pts[-1], 13, AM, RX, 3)
    return s + T("PEGUEI UM", 412, 58) + T("ATALHO", 482, 88, AM)

def dragao(dobras, giro=90):
    """Tira de papel dobrada ao meio várias vezes: vincos em 90 graus, menos o do meio, que gira `giro` (180 = ainda fechado)."""
    v = []
    for d in range(dobras): v = [90 * x for x in v]; v = v + [giro if d == dobras - 1 else 90] + [-x for x in reversed(v)]; v = [x / 90 for x in v]
    a = 0; p = [(0.0, 0.0), (1.0, 0.0)]
    for x in v: a += x * 90; p.append((p[-1][0] + math.cos(math.radians(a)), p[-1][1] + math.sin(math.radians(a))))
    return p
def papel(t):
    q = 8 if t < 1.4 else min(8, (t - 1.4) / .42); n = min(8, int(q) + 1); u = suave((q - n + 1) * 1.3)
    p = dragao(n, 180 - 90 * u); xs, ys = zip(*p); mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    fx, fy = zip(*dragao(8)); e = min(430 / (max(fx) - min(fx)), 300 / (max(fy) - min(fy)))
    return L([(256 + e * (x - mx), 184 + e * (y - my)) for x, y in p], AM, 8) + T("TUDO SE", 404, 60) + T("DESDOBRA", 474, 82, AG)

def _samambaia(n):
    r = np.random.default_rng(7).random(n + 20); x = y = 0.0; p = []
    for v in r:
        if v < .01: x, y = 0, .16 * y
        elif v < .86: x, y = .85 * x + .04 * y, -.04 * x + .85 * y + 1.6
        elif v < .93: x, y = .2 * x - .26 * y, .23 * x + .22 * y + 1.6
        else: x, y = -.15 * x + .28 * y, .26 * x + .24 * y + .44
        p.append((x, y))
    return p[20:]
def samambaia(t):
    n = 5000 if t < 1.6 else int(30 * (5000 / 30) ** min(1, (t - 1.6) / 2.8))
    d = "".join(f"M{248 + 34 * x:.1f},{356 - 33 * y:.1f}h0" for x, y in _samambaia(5000)[:n])
    return f'<path d="{d}" stroke="{VE}" stroke-width="3.6" stroke-linecap="round"/>' + T("DO CAOS", 412, 66) + T("NASCE A ORDEM", 470, 60, AM)

def crescer(t):
    g = 9 if t < 1.6 else min(9, .3 + 8.7 * (t - 1.6) / 2.8); cam = [[] for _ in range(9)]
    def ramo(x, y, a, c, n):
        u = min(1, g - n)
        if n == 9 or u <= 0: return
        x1, y1 = x + c * u * math.cos(a), y - c * u * math.sin(a); cam[n].append(f"M{x:.1f},{y:.1f}L{x1:.1f},{y1:.1f}")
        for lado in (1, -1): ramo(x1, y1, a + lado * math.radians(27), c * .76, n + 1)
    ramo(256, 356, pi / 2, 84, 0); cores = ["#A8683C"] * 4 + [PINHO] * 2 + [VE] * 3
    s = "".join(f'<path d="{"".join(c)}" stroke="{cores[n]}" stroke-width="{max(4, 20 * .74 ** n):.1f}" stroke-linecap="round" fill="none"/>' for n, c in enumerate(cam) if c)
    return s + T("CRESCER", 420, 84, AM) + T("LEVA TEMPO", 480, 62)

ALVO = -1.7625  # em torno da cópia em miniatura, de centro -1,75488 (raiz de c³ + 2c² + c + 1)
def mandel(t):
    k = .5 - .5 * math.cos(2 * pi * t / 4); w0, w1 = 3.3, .078; w = w0 * (w1 / w0) ** k; W, H = 560, 385
    c0 = ALVO + (-.65 - ALVO) * (w - w1) / (w0 - w1); x = np.linspace(-.5, .5, W) * w; y = np.linspace(.5, -.5, H) * w * H / W
    c = (x[None, :] + 1j * y[:, None] + c0).ravel(); it = np.zeros(c.size); z = np.zeros_like(c); vivo = np.arange(c.size)
    for i in range(1, 161):
        z = z * z + c; fora = np.abs(z) > 2; it[vivo[fora]] = i; z, c, vivo = z[~fora], c[~fora], vivo[~fora]
    faixa = np.searchsorted([4, 7, 12, 22, 42, 80], it, side="right"); faixa[it == 0] = 7
    pal = np.array([[int(h[j:j + 2], 16) for j in (1, 3, 5)] for h in (MED, "#4A3DAE", LI, AG, VE, AM, CO, RX)], np.uint8)
    b = io.BytesIO(); Image.fromarray(pal[faixa].reshape(H, W, 3)).save(b, "PNG")
    im = f'<clipPath id="m"><rect x="36" y="26" width="440" height="302" rx="22"/></clipPath><image x="36" y="26" width="440" height="302.5" clip-path="url(#m)" href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/>'
    return im + T("OLHANDO DE PERTO", 396, 54) + T("TEM MAIS", 468, 84, AM)

# ------------------------------------------------------------------ física
def ret(x, y, w, h, cor, borda="none", larg=0, rx=0): return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx}" fill="{cor}" stroke="{borda}" stroke-width="{larg}"/>'
def vaivem(x, a, b):
    """Posição de quem anda em linha reta e rebate nas paredes a e b."""
    q = (x - a) % (2 * (b - a)); return a + min(q, 2 * (b - a) - q)

def maca(x, y, op=1):
    s = C(x - 11, y, 23, CO) + C(x + 11, y, 23, CO) + L([(x, y - 18), (x + 5, y - 36)], "#A8683C", 7) + f'<ellipse cx="{x+19}" cy="{y-33}" rx="13" ry="7" fill="{VE}"/>'
    return G(s, f'opacity="{op}"')
QUEDA = [k * k / 16 for k in range(5)]  # fração da queda em tempos iguais
def gravidade(t):
    y0, h = 52, 252; u = 1 if t < 1.2 else min(1, (t - 1.2) / 1.6); s = L([(110, 336), (402, 336)], LI, 12)
    for k, q in enumerate(QUEDA):
        if u >= k / 4 - 1e-9:
            y = y0 + h * q; s += L([(262, y), (298, y)], BR, 6) + (maca(190, y, .3) if k < 4 else "")
            if k: s += T(str(2 * k - 1), y0 + h * (q + QUEDA[k - 1]) / 2 + 12, 24 + 6 * k, AM, 338, 999)
    return s + maca(190, y0 + h * u * u) + T("ENTENDI A GRAVIDADE", 398, 50) + T("DA SITUAÇÃO", 468, 76, AM)

def inercia(t):
    s = L([(40, 304), (472, 304)], LI, 9)
    for i in range(5):  # o chão passa sempre no mesmo ritmo: 110 px a cada 1,2 s
        x = 36 + (110 * i - 110 * t / 1.2) % 550 - 55
        a, b = max(40, x), min(472, x + 44)
        if b > a: s += L([(a, 328), (b, 328)], BR, 9)
    s += ret(96, 168, 58, 114, CO, RX, 4, 20) + ret(358, 168, 58, 114, CO, RX, 4, 20) + ret(132, 214, 248, 68, "#D94F58", RX, 4, 14)
    s += L([(120, 290), (120, 298)], BR, 12) + L([(392, 290), (392, 298)], BR, 12)
    s += L([(214, 194), (300, 196)], AG, 38) + L([(300, 192), (336, 168), (372, 160)], MED, 24) + L([(222, 200), (262, 178)], AM, 13) + C(176, 176, 27, "#E8B58A")
    return s + seta(176, 112, 346, 112, AM, 16, 46) + T("v constante", 82, 40, AM, 256, 999) + T("SIGO", 402, 68) + T("NA INÉRCIA", 474, 78, AM)

def reacao(t):
    """Carrinhos de massas m e 2m: forças iguais e opostas, e o leve anda o dobro."""
    u = 0 if t < 1 else min(1, (t - 1) / 1.2) if t < 2.4 else 1 - suave((t - 2.4) / .8); d = 46 * u
    a, b = 128 - 2 * d, 288 + d; f = 1 if t < 1 else max(0, 1 - (t - 1) / .4) if t < 2.4 else suave((t - 2.8) / .4)
    s = L([(40, 300), (472, 300)], LI, 9)
    for x, w, h, cor, m in ((a, 90, 78, AM, "m"), (b, 140, 104, AG, "2m")):
        s += ret(x, 262 - h, w, h, cor, RX, 4, 12) + T(m, 262 - h / 2 + 15, 48, RX, x + w / 2, 999) + C(x + 22, 274, 18, BR, RX, 5) + C(x + w - 22, 274, 18, BR, RX, 5)
    fim = max(a + 90, b - 104); n = 8  # mola presa no carrinho maior; solta, mede 104
    s += L([(b, 224)] + [(b - (b - fim) * (j + .5) / n, 224 + (15 if j % 2 else -15)) for j in range(n)] + [(fim, 224)], BR, 7)
    if f > 0: s += G(seta(198, 122, 88, 122, CO, 18, 46) + seta(314, 122, 424, 122, CO, 18, 46) + T("F", 98, 50, CO, 150, 999) + T("F", 98, 50, CO, 362, 999), f'opacity="{f:.3f}"')
    return s + T("TODA AÇÃO", 386, 72) + T("TEM REAÇÃO", 462, 72, AM)

BETA, ALT, TIQUE = math.sqrt(3) / 2, 126, .8  # velocidade do relógio em frações da luz; altura; segundos por tique parado
def tempo(t):
    """Relógios de luz: a 87% da velocidade da luz, o que se move bate metade dos tiques."""
    r = 3.2 if t < .8 else t - .8; gama = 1 / math.sqrt(1 - BETA ** 2); c = ALT / TIQUE; s = ret(26, 14, 460, 210, MED, rx=20)
    x0 = 214; x1 = vaivem(x0 + BETA * c * r, x0, x0 + BETA * c * TIQUE * gama)
    s += L([(x0, 56 + ALT), (x0 + BETA * c * TIQUE * gama, 56)], LI, 5, extra='stroke-dasharray="3 13"') + L([(80, 56), (80, 56 + ALT)], LI, 5, extra='stroke-dasharray="3 13"')
    for x, ritmo, cor in ((80, 1, AM), (x1, 1 / gama, AG)):
        y = 56 + ALT - vaivem(c * r * ritmo, 0, ALT)
        s += L([(x - 36, 36), (x + 36, 36)], BR, 14) + L([(x - 36, 76 + ALT), (x + 36, 76 + ALT)], BR, 14) + C(x, y, 17, cor)
    s += T(str(int(r / TIQUE + 1e-6)), 298, 92, AM, 80, 999) + T(str(int(r / TIQUE / gama + 1e-6)), 298, 92, AG, x0 + BETA * c * TIQUE * gama / 2, 999)
    return s + T("O TEMPO", 388, 74) + T("É RELATIVO", 466, 78, AM)

_r = np.random.default_rng(3); GAS = [(118 + 34 * (i % 4), 292 - 34 * (i // 4), g, [AM, AG, CO, VE][i % 4]) for i, g in enumerate(_r.uniform(0, 2 * pi, 20))]
def entropia(t):
    """Gás ideal que sai arrumado de um canto e ocupa a casa toda."""
    def gas(tau, op): return G("".join(C(vaivem(x + 130 * tau * math.cos(g), 112, 400), vaivem(y + 130 * tau * math.sin(g), 138, 298), 13, cor) for x, y, g, cor in GAS), f'opacity="{op:.3f}"')
    s = L([(94, 118), (94, 316), (418, 316), (418, 118)], BR, 12, MED) + L([(62, 126), (256, 24), (450, 126)], CO, 20, MED)
    v = suave((t - .8) / .4)
    if v < 1: s += gas(3 + t, 1 - v)
    if v > 0: s += gas(max(0, t - 1.6), v)
    return s + T("MINHA CASA SÓ", 392, 62) + T("GANHA ENTROPIA", 460, 62, AM)

CARGA = 104  # as cargas ficam em x = -104 (+) e x = 104 (-)
def campo(x, y):
    a, b = math.hypot(x + CARGA, y) ** 3, math.hypot(x - CARGA, y) ** 3
    return (x + CARGA) / a - (x - CARGA) / b, y / a - y / b
def linha(g):
    x, y = -CARGA + 30 * math.cos(math.radians(g)), 30 * math.sin(math.radians(g)); p = [(x, y)]
    while math.hypot(x - CARGA, y) > 30 and len(p) < 2000:
        ex, ey = campo(x, y); m = math.hypot(ex, ey); ex, ey = campo(x + ex / m, y + ey / m); m = math.hypot(ex, ey); x += 2 * ex / m; y += 2 * ey / m; p.append((x, y))
    return p
LINHAS = [linha(g) for g in (0, 32, -32, 62, -62, 78, -78)]
def opostos(t):
    s = ""; f = t / 2.4
    for p in LINHAS:
        q = [(256 + x, 176 + y) for x, y in p]; s += L(q[::4] + [q[-1]], LI, 7); n = max(1, round(len(q) / 65))
        s += "".join(C(*q[int((i + f * 2) % n / n * (len(q) - 1))], 10, AM) for i in range(n))
    s += C(256 - CARGA, 176, 44, CO, BR, 7) + C(256 + CARGA, 176, 44, "#2F7FD6", BR, 7) + L([(130, 176), (174, 176)], BR, 13) + L([(152, 154), (152, 198)], BR, 13) + L([(338, 176), (382, 176)], BR, 13)
    return s + T("OS OPOSTOS", 402, 70) + T("SE ATRAEM", 474, 80, AM)

def diapasao(x, d, cor):
    lados = "".join(L([(x + k * 28, 214)] + [(x + k * (28 + d * (j / 8) ** 2), 214 - 21 * j) for j in range(1, 9)], cor, 17) for k in (1, -1))
    return lados + L([pol(x, 214, 28, g) for g in range(180, 361, 10)], cor, 17) + L([(x, 244), (x, 318)], cor, 17)
def sintonia(t):
    """Ressonância: o primeiro diapasão vibra, o som chega e o segundo passa a vibrar na mesma frequência."""
    if t < 1.6: a = b = 1 - suave((t - 1) / .5)
    else: a = suave((t - 1.8) / .2); b = suave((t - 2.7) / 1.1)
    o = 11 * math.sin(2 * pi * t / .32 + .8); s = diapasao(92, a * o, AM) + diapasao(420, b * o, AG)
    for i in range(12):  # frentes de onda a cada 0,4 s, a 210 px/s
        for ini in (1.8 + .4 * i, 1.8 + .4 * i - 4.8):
            r = 210 * (t - ini); ligado = 1.8 <= ini < 4.8 or ini < 1 and ini + 4.8 >= 1.8
            if ligado and 60 < r < 270: s += L([pol(92, 130, r, g) for g in range(-24, 25, 4)], BR, 9, extra=f'opacity="{min(1, (r - 60) / 25, (270 - r) / 40):.3f}"')
    return s + T("ESTAMOS NA", 384, 58) + T("MESMA FREQUÊNCIA", 456, 62, AM)

_r = np.random.default_rng(5); MOL = [(a, b, g) for a, b, g in zip(_r.random(16), _r.random(16), _r.uniform(0, 2 * pi, 16))]
def pressao_v(t): k = .5 + .5 * math.cos(2 * pi * t / 4); return 208 - 104 * k  # altura do gás: 104 (pressão 2) a 208 (pressão 1)
def pressao(t):
    h = pressao_v(t); topo = 316 - h; p = 208 / h; s = ret(70, 60, 212, 262, MED)
    for i, (a, b, g) in enumerate(MOL):  # em 4 s cada molécula fecha um número inteiro de idas e voltas
        x = vaivem(a + t / 2 * (1 + i % 2) * (1 if math.cos(g) > 0 else -1), 0, 1); y = vaivem(b + t / 2 * (1 + i // 2 % 2) * (1 if math.sin(g) > 0 else -1), 0, 1)
        s += C(92 + 168 * x, topo + 16 + (h - 32) * y, 11, AG)
    s += L([(70, 60), (70, 322), (282, 322), (282, 60)], BR, 13) + ret(80, topo - 26, 192, 26, AM, RX, 3, 5) + seta(176, topo - 92, 176, topo - 30, CO, 20, 44)
    cx, cy = 394, 190; s += L([(288, 290), (cx, 290), (cx, cy + 70)], BR, 13) + C(cx, cy, 74, BR, LI, 11)
    s += "".join(L([pol(cx, cy, 62, 210 - 60 * j), pol(cx, cy, 48, 210 - 60 * j)], RX, 7) for j in range(5))
    return s + L([(cx, cy), pol(cx, cy, 50, 210 - 240 * (p - .5) / 2)], CO, 11) + C(cx, cy, 12, RX) + T("TRABALHO BEM", 398, 62) + T("SOB PRESSÃO", 470, 72, AM)

# ------------------------------------------------------------------ física do Pará
AZ, PELE, PAU = "#2F7FD6", "#C98F62", "#A8683C"
def elipse(x, y, a, b, cor, giro=0): return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{a}" ry="{b}" fill="{cor}" transform="rotate({giro} {x:.2f} {y:.2f})"/>'
def quadro(s, x, y, w, h, i): return f'<clipPath id="{i}">{ret(x, y, w, h, "#fff", rx=22)}</clipPath>' + G(ret(x, y, w, h, MED) + s, f'clip-path="url(#{i})"')
def acaizeiro(x, y, h):
    s = L([(x, y), (x + 4, y - h / 2), (x, y - h)], PAU, 8)
    for g in (15, 50, 90, 130, 165): s += L([(x, y - h), pol(x, y - h, 30, g), pol(x + (18 if g < 90 else -18 if g > 90 else 0), y - h + 10, 34, g)], VE, 8)
    return s

def periodo(comp): return 2 * pi * math.sqrt(comp / 9.8)
BALANCO = 12  # graus para cada lado
def rede(t):
    """Rede vista pelos pés: pêndulo de 2 m, com o período verdadeiro de 2,8 s."""
    g = BALANCO * math.cos(2 * pi * t / 2.8); x, y = 256, 34
    s = L([(x, y), (x, 316)], LI, 5, extra='stroke-dasharray="3 14"') + L([pol(x, y, 282, a) for a in range(-102, -77, 2)], LI, 6)
    c = L([(x, y), (x - 84, 180)], BR, 7) + L([(x, y), (x + 84, 180)], BR, 7)
    pano = f"M{x-84},180C{x-80},300 {x+80},300 {x+84},180Z"
    c += f'<clipPath id="r"><path d="{pano}"/></clipPath><g clip-path="url(#r)">' + ret(x - 90, 170, 180, 120, AG) + "".join(ret(x - 90, 196 + 24 * j, 180, 10, [BR, CO][j % 2]) for j in range(4)) + "</g>"
    c += "".join(L([(x - 84 + 12 * j, 180), (x - 84 + 12 * j, 197)], BR, 4) for j in range(1, 14)) + L([(x - 86, 180), (x + 86, 180)], BR, 9)
    c += "".join(elipse(x + k * 26, 188, 19, 33, PELE, k * 12) + "".join(C(x + k * 33 + (j - 1.5) * 10, 154, 6, PELE) for j in range(4)) for k in (1, -1))
    s += G(c, f'transform="rotate({g:.3f} {x} {y})"') + L([(180, 28), (318, 28)], PAU, 20) + T("T = 2,8 s", 76, 38, AM, 416, 999)
    return s + T("ESTOU EM PERÍODO", 390, 60) + T("DE DESCANSO", 464, 76, AM)

def kmh(h): return 3.6 * math.sqrt(2 * 9.8 * h)  # velocidade depois de cair h metros, sem contar o ar
def manga(t):
    u = 1 if t < 1.2 else min(1, (t - 1.2) / 1.43); y = 128 + 172 * u * u
    s = L([(96, 322), (96, 110)], PAU, 34) + L([(96, 170), (180, 100)], PAU, 18) + L([(50, 326), (470, 326)], LI, 10)
    s += "".join(C(a, b, r, PINHO) for a, b, r in ((70, 80, 46), (140, 58, 48), (214, 62, 46), (280, 78, 40))) + "".join(elipse(a, b, 12, 16, AM) for a, b in ((70, 104), (150, 92), (214, 98)))
    s += L([(368, 128), (368, 312)], BR, 6) + L([(354, 128), (382, 128)], BR, 6) + L([(354, 312), (382, 312)], BR, 6) + T("10 m", 234, 40, BR, 430, 999)
    s += elipse(296, y, 19, 25, AM, 15) + elipse(302, y + 6, 9, 14, CO, 15) + L([(294, y - 24), (292, y - 34)], PAU, 6)
    return s + T(str(round(kmh(10 * u * u))), 236, 78, AM, 200, 999) + T("km/h", 276, 36, BR, 200, 999) + T("ÉGUA,", 398, 72) + T("OLHA A MANGA!", 472, 66, AM)

def chuva(t):
    """Ciclo da água: o sol evapora o rio, o vapor sobe e esfria, a nuvem se forma e chove."""
    f = t / 2.4; s = "".join(L([pol(104, 92, 50, g + 15 * math.sin(2 * pi * f)), pol(104, 92, 66, g + 15 * math.sin(2 * pi * f))], AM, 8) for g in range(0, 360, 45)) + C(104, 92, 38, AM)
    for i in range(9):
        u = (f + i / 9) % 1; s += G(C(66 + 34 * (i % 4) + 60 * u * u, 290 - 150 * u, 8, AG), f'opacity="{min(1, 5 * u, 5 * (1 - u)):.3f}"')
    for i in range(14):
        u = (2 * f + i * .37) % 1; x = 250 + 15 * i; y = 150 + 126 * u; s += L([(x, y), (x - 5, y + 20)], AG, 7)
    s += "".join(C(a, b, r, BR) for a, b, r in ((262, 122, 38), (312, 86, 50), (376, 92, 46), (430, 124, 36))) + ret(262, 110, 168, 50, BR, rx=20)
    s += L([(x, 312 + 7 * math.sin(2 * pi * (x / 88 + f))) for x in range(20, 493, 4)] + [(492, 336), (20, 336)], AZ, 6, AZ, True)
    return quadro(s, 26, 16, 460, 318, "ch") + T("MARCA PRA", 398, 66) + T("DEPOIS DA CHUVA", 468, 62, AM)

def pororoca(t):
    """A onda da maré sobe o rio. A câmera vai com a onda: as margens é que passam."""
    f = t / 2.4; s = "".join(acaizeiro(-20 + 120 * i - 120 * f, 236, 120 + 24 * (i % 1)) for i in range(6)) + ret(20, 228, 480, 42, PINHO)
    s += ret(20, 268, 480, 80, AZ)
    alto = [(x, 168 + 15 * math.cos(2 * pi * (330 - x) / 104)) for x in range(20, 331, 5)]
    s += L(alto + [(356, 200), (372, 236), (392, 262), (420, 272), (420, 350), (20, 350)], AG, 6, AG, True) + L(alto, BR, 9)
    for i in range(16):
        a = 2 * pi * (i / 16 + f); s += C(362 + (i % 3 - 1) * 9 + 26 * math.cos(a), 218 + (i % 4) * 9 + 32 * math.sin(a), 9 + i % 3 * 3, BR)
    s += seta(130, 262, 262, 262, AM, 16, 42)
    s += "".join(L([(a, 304), (a + 22, 304)], BR, 6) for a in [430 + (30 * i - 60 * f) % 60 for i in (0, 1)])
    return quadro(s, 26, 16, 460, 318, "po") + T("CHEGUEI FEITO", 398, 62) + T("POROROCA", 474, 84, AM)

def tacaca(t):
    f = t / 2.4; s = ""
    for k, x in enumerate((176, 256, 336)):
        p = [(x + 15 * math.sin(2 * pi * (j / 14 + f + k / 3)), 150 - 8.5 * j) for j in range(15)]
        s += "".join(L(p[j:j + 2], BR, 12, extra=f'opacity="{1 - j / 16:.2f}"') for j in range(14))
    s += f'<path d="M92,196C98,300 180,336 256,336C332,336 414,300 420,196Z" fill="#4A2A18" stroke="{PAU}" stroke-width="8"/>'
    s += L([(120 + 8 * j, 262 + 9 * math.sin(2 * pi * j / 8.5)) for j in range(35)], AM, 6) + f'<ellipse cx="256" cy="196" rx="164" ry="42" fill="{AM}" stroke="{PAU}" stroke-width="12"/>'
    s += "".join(elipse(x, y, 25, 12, PINHO, g) for x, y, g in ((160, 200, 20), (192, 180, -25), (300, 214, 15), (350, 196, -20)))
    for x, y in ((236, 196), (300, 184)): s += L([pol(x, y, 19, a) for a in range(-30, 211, 15)], CO, 14) + L([pol(x, y, 19, 210), (x - 27, y + 18)], CO, 7)
    return s + T("TROCANDO CALOR", 402, 60) + T("COM O TACACÁ", 470, 66, AM)

def acai(t):
    """A mesma bolinha afunda três vezes mais devagar no açaí grosso."""
    if t < 1.6: q = .5 + t / 3.2
    elif t < 2: q = 1
    elif t < 2.8: q = None
    else: q = (t - 2.8) / 3.2
    s = ""
    for x, cor, nome, k in ((140, "#8E4C9E", "FINO", 3), (372, "#4C1A5E", "GROSSO", 1)):
        u = min(1, k * q) if q is not None else 1 - suave((t - 2) / .6)
        s += L([(x - 74, 72), (x - 58, 278), (x + 58, 278), (x + 74, 72)], BR, 12, cor) + L([(x - 72, 92), (x + 72, 92)], "#C58AD0", 8)
        s += C(x, 114 + 136 * u, 20, AM) + T(nome, 52, 46, BR, x, 999)
    return s + T("AÇAÍ DO GROSSO:", 366, 60) + T("ALTA VISCOSIDADE", 436, 60, AM)

def peso(t):
    """Peixe na balança de mola, em movimento harmônico simples."""
    d = 16 * math.cos(2 * pi * t / 1.6); y = 150 + d; n = 12; s = L([(150, 26), (330, 26)], PAU, 20)
    s += L([(240, 32)] + [(240 + (22 if j % 2 else -22), 44 + (y - 56) * (j + .5) / n) for j in range(n)] + [(240, y - 10), (240, y + 8)], BR, 8)
    s += L([(150, 60), (150, 190)], LI, 7) + "".join(L([(150, 60 + 26 * j), (170, 60 + 26 * j)], LI, 6) for j in range(6)) + L([(180, y - 10), (240, y - 10)], AM, 9)
    c = L([(240, 290), (208, 330), (240, 316), (272, 330)], AG, 8, AG, True) + L([(276, 214), (300, 240), (274, 252)], AG, 6, AG, True) + elipse(240, 222, 42, 76, AG) + elipse(228, 226, 20, 56, "#8FE0EA") + C(252, 176, 8, RX)
    s += G(c, f'transform="translate(0 {d:.2f})"') + seta(326, 196 + d, 326, 306 + d, CO, 18, 42) + T("P = mg", 264, 38, CO, 426, 999)
    return s + T("FUI VER", 408, 72) + T("O PESO", 484, 92, AM)

BARCO, MARE = 3, 2  # velocidades em relação à água e da água em relação à margem
def popopo(t):
    """Câmera no barco: a água passa a 3 e a margem a 3 - 2 = 1."""
    f = t / 3.2; s = "".join(acaizeiro(-20 + 120 * i - 120 * (BARCO - MARE) * f, 180, 72) for i in range(6)) + ret(20, 172, 480, 24, PINHO) + ret(20, 194, 480, 150, AZ)
    for lin, y in enumerate((212, 316)):
        for i in range(6): a = 10 + 60 * lin + 120 * i - (120 * BARCO * f) % 120; s += L([(a, y), (a + 38, y)], AG, 8)
    for i in range(4):
        u = (2 * f + i / 4) % 1; s += G(C(176 - 100 * u, 128 - 44 * u, 7 + 11 * u, BR), f'opacity="{.9 * (1 - u):.3f}"')
    b = 3 * math.sin(4 * pi * f)
    c = L([(122, 216), (398, 206), (350, 262), (150, 262)], BR, 8, BR, True) + L([(134, 232), (384, 226)], CO, 10) + L([(176, 210), (176, 138)], RX, 9)
    c += "".join(L([(x, 212), (x, 164)], BR, 8) for x in (204, 264, 324)) + L([(190, 160), (344, 156)], AM, 18) + C(298, 184, 13, PELE) + L([(298, 200), (298, 210)], CO, 20)
    s += G(c, f'transform="translate(0 {b:.2f})"') + seta(214, 48, 214 + 50 * BARCO, 48, AM, 16, 42) + T("BARCO", 60, 34, AM, 130, 999) + seta(330, 290, 330 - 50 * MARE, 290, BR, 16, 42) + T("MARÉ", 302, 34, BR, 400, 999)
    return quadro(s, 26, 16, 460, 318, "bo") + T("CONTRA A MARÉ,", 394, 60) + T("DEVAGAR EU CHEGO", 464, 60, AM)

# ------------------------------------------------------------------ Santarém
BARRO, TAPAJOS, AREIA, PALHA, CEU = "#B98545", "#1FA3A8", "#F3DDA6", "#C9973F", "#8FD3F0"
def onda(y, amp, comp, f, x0=20, x1=492): return [(x, y + amp * math.sin(2 * pi * (x / comp + f))) for x in range(x0, x1 + 1, 4)]
def agua(y, cor, f, amp=6, comp=118): return L(onda(y, amp, comp, f) + [(492, 345), (20, 345)], cor, 4, cor, True)

def encontro(t):
    """Amazonas barrento e Tapajós esverdeado, lado a lado, com redemoinhos na divisa."""
    f = t / 2.4; divisa = [(x, 176 + 10 * math.sin(2 * pi * (x / 118 - f)) + 4 * math.sin(4 * pi * (x / 118 - f))) for x in range(20, 493, 4)]
    s = ret(20, 10, 480, 330, BARRO) + L(divisa + [(492, 345), (20, 345)], TAPAJOS, 4, TAPAJOS, True) + L(divisa, BR, 8)
    for y, cor, k in ((52, "#D8A868", 0), (136, "#D8A868", .5), (222, "#6FD6D2", .3), (306, "#6FD6D2", .8)):
        for i in range(6): x = -60 + 118 * ((i + k + f) % 6); s += L([(x + 4 * j, y + 5 * math.sin(j)) for j in range(13)], cor, 7)
    return quadro(s + T("AMAZONAS", 110, 56, RX, 256, 999) + T("TAPAJÓS", 284, 56, RX, 256, 999), 26, 16, 460, 318, "en") + T("LADO A LADO,", 398, 66) + T("SEM SE MISTURAR", 468, 62, AM)

def alter(t):
    """A catraia atravessa para a Ilha do Amor."""
    f = t / 3.2; s = ret(20, 10, 480, 330, CEU) + "".join(L([pol(420, 82, 44, g), pol(420, 82, 57, g)], AM, 8) for g in range(0, 360, 45)) + C(420, 82, 33, AM) + f'<path d="M20,214C80,150 130,96 176,92C230,96 270,170 360,206L500,214Z" fill="{PINHO}"/>'
    s += f'<path d="M20,236C120,206 380,206 500,232L500,262L20,262Z" fill="{AREIA}"/>'
    for x in (318, 404): s += L([(x, 236), (x, 188)], PAU, 7) + L([(x, 160), (x - 36, 192), (x + 36, 192)], PALHA, 6, PALHA, True)
    s += agua(254, TAPAJOS, f * 2, 4)
    for i in range(5): x = (30 + 118 * i - 236 * f) % 590 - 60; s += L([(x, 318), (x + 40, 318)], "#6FD6D2", 7)
    x = (236 + 640 * f + 90) % 640 - 90; r = math.sin(2 * pi * 4 * f); y = 278 + 2 * r
    s += L([(x - 78, y - 16), (x + 78, y - 16), (x + 52, y + 18), (x - 52, y + 18)], CO, 8, CO, True) + L([(x - 70, y - 4), (x + 70, y - 4)], BR, 6)
    s += L([(x - 8, y - 22), (x - 8 - 8 * r, y - 52)], AM, 24) + C(x - 8 - 10 * r, y - 80, 15, PELE) + L([(x - 34 - 10 * r, y - 88), (x + 18 - 10 * r, y - 88)], PALHA, 10) + L([(x - 24 - 10 * r, y - 92), (x + 8 - 10 * r, y - 92)], PALHA, 13)
    s += L([(x + 2 - 8 * r, y - 48), (x + 24, y - 34)], PELE, 9) + L([(x + 14 - 12 * r, y - 46), (x + 36 + 30 * r, y + 34)], PAU, 8)
    return quadro(s, 26, 16, 460, 318, "al") + T("BORA PRA", 398, 70) + T("ALTER?", 480, 100, AM)

MESES = "JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ".split()
def nivel(m): return .5 + .5 * math.cos(2 * pi * (m - 4) / 12)  # cheia em maio (1), seca em novembro (0)
def praia(t):
    """A cheia cobre a praia e a seca a devolve, em um ano de 12 meses."""
    m = (4 + t / .4) % 12; y = 296 - 132 * nivel(int(m + 1e-6) + (m + 1e-6) % 1); f = t / 2.4
    s = ret(20, 10, 480, 330, CEU) + f'<path d="M20,250C130,196 330,196 500,262L500,345L20,345Z" fill="{AREIA}"/>' + acaizeiro(92, 230, 158)
    s += L([(196, 216), (196, 142)], PAU, 9) + L([(324, 216), (324, 142)], PAU, 9) + L([(260, 84), (164, 146), (356, 146)], PALHA, 10, PALHA, True) + "".join(L([(180 + 20 * i, 146), (180 + 20 * i, 156)], PALHA, 6) for i in range(9))
    s += ret(222, 186, 76, 12, PAU) + L([(232, 196), (232, 218)], PAU, 7) + L([(288, 196), (288, 218)], PAU, 7)
    s += G(agua(y, TAPAJOS, f), 'opacity=".9"') + L(onda(y, 6, 118, f), "#6FD6D2", 7)
    s += ret(374, 34, 94, 84, BR, rx=10) + ret(374, 34, 94, 26, CO, rx=10) + T(MESES[int(m + 1e-6)], 102, 38, RX, 421, 999)
    return quadro(s, 26, 16, 460, 318, "pr") + T("CALMA, A PRAIA", 398, 64) + T("VOLTA EM AGOSTO", 468, 62, AM)

def boto(x, y, giro, lado, cor, claro):
    s = f'<path d="M-72,2C-44,-38 28,-44 56,-14L96,-6Q100,0 94,4L58,10C30,30 -34,26 -72,2Z" fill="{cor}"/>' + L([(-66, 2), (-102, -20), (-92, 2), (-104, 22)], cor, 7, cor, True)
    s += L([(-18, -30), (-22, -52), (12, -32)], cor, 6, cor, True) + f'<path d="M58,6C30,24 -10,24 -40,14C-6,10 26,8 58,6Z" fill="{claro}"/>' + L([(14, 12), (-6, 40), (30, 16)], cor, 6, cor, True) + C(46, -10, 5, RX)
    return G(s, f'transform="translate({x:.2f} {y:.2f}) scale({lado} 1) rotate({giro:.2f})"')
def botos(t):
    """A disputa dos botos do Sairé: os dois saltam em parábola."""
    f = t / 2.4; p = (f + .5) % 1; dx, h = 120, 560; x = dx * (p - .5); y = 330 - h * p * (1 - p) * 1.35
    g = math.degrees(math.atan2(-h * 1.35 * (1 - 2 * p), dx * 2.2)); s = agua(262, AZ, -f, 7)
    s += boto(140 + x, y, g, 1, "#FF8FB8", "#FFC4D9") + boto(372 - x, y, g, -1, "#8E9BB3", "#D5DCE8") + agua(286, TAPAJOS, f, 7)
    for c in (1, -1):
        for i in range(5):
            for ini in (.16, .84):
                u = ((p - ini + .04) % 1) / .22
                if u < 1: b = 256 - c * 116 + c * dx * (ini - .5); s += C(b + (i - 2) * 24 * u, 278 - (60 + 14 * (i % 2)) * 4 * u * (1 - u) * .8, 7, BR)
    return quadro(s, 26, 16, 460, 318, "bt") + T("TUCUXI OU", 398, 70) + T("COR DE ROSA?", 470, 70, AM)

def muiraquita(t):
    """Amuleto de pedra verde em forma de sapo, pendurado no cordão."""
    g = 7 * math.sin(2 * pi * t / 2.4); V1, V2, V3 = "#2FA36B", "#1C7A4D", "#7FE0AE"
    c = L([(256, 88), (176, 6)], PALHA, 9) + L([(256, 88), (336, 6)], PALHA, 9)
    for k in (1, -1):
        c += L([(256 + k * 50, 190), (256 + k * 104, 164), (256 + k * 92, 124)], V1, 30) + L([(256 + k * 48, 264), (256 + k * 108, 246), (256 + k * 96, 312), (256 + k * 62, 316)], V1, 32)
        c += L([(256 + k * 58, 188), (256 + k * 100, 165)], V2, 6) + L([(256 + k * 60, 262), (256 + k * 104, 250)], V2, 6)
    c += elipse(256, 232, 66, 88, V1) + elipse(256, 134, 56, 46, V1) + C(218, 108, 21, V1) + C(294, 108, 21, V1) + C(218, 108, 11, V2) + C(294, 108, 11, V2) + C(256, 96, 9, RX)
    c += L([(226, 152), (286, 152)], V2, 7) + "".join(L([(256 - a, y), (256, y + 14), (256 + a, y)], V2, 7) for a, y in ((36, 194), (42, 222), (38, 250), (28, 276)))
    c += L([(206, 206), (202, 232), (208, 262)], V3, 8, extra=f'opacity="{.5 + .5 * math.cos(2 * pi * t / 2.4):.3f}"')
    return G(c, f'transform="rotate({g:.3f} 256 6)"') + T("MUIRAQUITÃ", 404, 72, VE) + T("PRA DAR SORTE", 470, 62)

def piracaia(t):
    """Peixe assando na fogueira, na beira do rio."""
    f = t / 2.4; s = agua(222, TAPAJOS, f, 5) + f'<path d="M20,276C140,254 370,254 500,276L500,345L20,345Z" fill="{AREIA}"/>'
    for cor, w, h in ((CO, 74, 116), ("#FF9A4D", 50, 84), (AM, 28, 52)):
        p = []
        for j in range(21):
            u = j / 20; alt = h * math.sin(pi * u) ** .8 * (.72 + .28 * abs(math.sin(3 * pi * u + .5))); p.append((256 - w + 2 * w * u + 9 * math.sin(2 * pi * (2 * f + u * 1.5)) * alt / h, 304 - alt * (1 + .13 * math.sin(2 * pi * (3 * f + 2 * u)))))
        s += L(p, cor, 6, cor, True)
    s += L([(184, 314), (328, 298)], PAU, 18) + L([(184, 298), (328, 314)], "#7E4A28", 18)
    for x in (104, 408): s += L([(x, 306), (x, 132)], PAU, 10) + L([(x, 136), (x - 13, 116)], PAU, 9) + L([(x, 136), (x + 13, 116)], PAU, 9)
    s += L([(84, 130), (428, 130)], PALHA, 8)
    s += L([(178, 130), (132, 98), (146, 130), (132, 162)], "#9AA7B8", 7, "#9AA7B8", True) + elipse(262, 130, 100, 44, "#B8C3D1") + L([(230, 90), (262, 70), (290, 92)], "#9AA7B8", 7, "#9AA7B8", True) + C(330, 120, 7, RX) + L([pol(284, 130, 38, a) for a in range(-50, 51, 10)], RX, 5)
    s += "".join(L([(x, 106), (x - 14, 154)], "#7E4A28", 7) for x in (212, 244, 276))
    for i in range(3):
        u = (f + i / 3) % 1; s += G(C(196 + 60 * i + 10 * math.sin(2 * pi * (f + i / 3)), 84 - 60 * u, 6 + 9 * u, BR), f'opacity="{.7 * math.sin(pi * u):.3f}"')
    return quadro(s, 26, 16, 460, 318, "pi") + T("HOJE TEM", 398, 72) + T("PIRACAIA!", 476, 84, AM)

def perola(t):
    """Pôr do sol no Tapajós, com uma canoa passando."""
    f = t / 3.2; s = ret(20, 10, 480, 330, "#E8505B") + C(256, 206, 190, "#F47A4F") + C(256, 206, 138, "#FBA94C") + C(256, 206, 88, "#FFF1C4")
    s += ret(20, 208, 480, 140, "#1C6E8C") + f'<path d="M20,208L20,196C120,184 170,204 230,208ZM500,208L500,190C420,188 360,202 310,208Z" fill="{RX}"/>'
    for i in range(6): w = 92 - 11 * i + 12 * math.sin(2 * pi * (2 * f + i * .29)); d = 7 * math.sin(2 * pi * (f + i * .4)); s += L([(256 - w + d, 224 + 20 * i), (256 + w + d, 224 + 20 * i)], "#FBA94C" if i % 2 else "#FFF1C4", 9)
    x = (150 + 640 * f + 90) % 640 - 90; y = 262 + 2 * math.sin(4 * pi * f); r = math.sin(6 * pi * f)
    s += L([(x - 66, y - 12), (x - 40, y + 6), (x + 40, y + 6), (x + 66, y - 12)], RX, 10, RX, True) + L([(x - 14, y - 8), (x - 12, y - 34)], RX, 20) + C(x - 11, y - 58, 13, RX) + L([(x - 8, y - 38), (x + 12, y - 30)], RX, 8) + L([(x + 4, y - 48), (x + 18 + 14 * r, y + 22)], RX, 7)
    return quadro(s, 26, 16, 460, 318, "pe") + T("PÉROLA DO", 398, 70) + T("TAPAJÓS", 478, 92, AM)

def mocorongo(t):
    """Coração com os dois rios dentro, batendo."""
    f = t / 1.6; k = 1 + .07 * (math.exp(-((f - .25) / .06) ** 2) + .7 * math.exp(-((f - .45) / .06) ** 2)); p = []
    for j in range(121): a = 2 * pi * j / 120; p.append((256 + 9.6 * 16 * math.sin(a) ** 3, 168 - 9.6 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))))
    d = [(x, 166 + 9 * math.sin(2 * pi * (x / 100 - f))) for x in range(80, 433, 4)]
    c = f'<clipPath id="co">{L(p, "none", 0, "#fff", True)}</clipPath>' + G(ret(80, 10, 352, 340, BARRO) + L(d + [(432, 350), (80, 350)], TAPAJOS, 4, TAPAJOS, True) + L(d, BR, 8), 'clip-path="url(#co)"') + L(p, BR, 12, "none", True)
    return zoom(c, 256, 176, k) + T("MOCORONGO", 404, 72, AM) + T("COM ORGULHO", 472, 66)

# id: (título, figurinha do ícone, [(nome, função, duração em segundos, texto alternativo)])
PACOTES = {
    "natal": ("Natal com matemática", "arvore-de-pascal", [
        ("ho-ho-ho", hohoho, 4.8, "Feliz Natal: HO vezes HO vezes HO é igual a HO ao cubo"),
        ("arvore-de-pascal", arvore, 3.2, "Boas festas, com a árvore feita do triângulo de Pascal"),
        ("noite-feliz", estrela, 4.8, "Noite feliz, com a estrela de cinco pontas traçada sem tirar o lápis do papel"),
        ("so-mais-um-pedacinho", panetone, 5.04, "Só mais um pedacinho: do panetone resta 1/2, 1/4, 1/8, 1/16"),
        ("amigo-secreto", amigo, 3.92, "Amigo secreto: 63% de chance de alguém tirar o próprio nome"),
        ("alegria-sem-fim", floco, 4.8, "Alegria sem fim, com o floco de neve de Koch"),
    ]),
    "gatinhos": gatinhos.PACOTE,
    "ano-novo": ("Ano-Novo com matemática", "feliz-2027", [
        ("feliz-2027", ano, 2.4, "Feliz 2027, um ano primo"),
        ("contagem-regressiva", contagem, 6.4, "Feliz Ano-Novo, com contagem regressiva de 5 a 1"),
        ("mais-uma-volta", volta, 4.0, "Mais uma volta completa, com a Terra girando em torno do Sol"),
        ("sete-ondas", ondas, 5.2, "Pulei as 7 ondas, com uma bolinha pulando os 7 períodos de uma senoide"),
        ("menos-problemas", sinais, 3.2, "Menos problemas, mais soluções: feliz Ano-Novo"),
        ("um-por-cento", juros, 4.0, "1% melhor por dia: 1,01 elevado a 365 é cerca de 37,8"),
        ("tim-tim", brindes, 4.8, "Tim-tim: 10 pessoas, 45 brindes, cada par brindando uma vez"),
        ("saude-e-paz", infinito, 4.0, "Saúde e paz tendendo ao infinito"),
    ]),
    "fractais": ("Fractais", "olhando-de-perto", [
        ("olhando-de-perto", mandel, 4.0, "Olhando de perto tem mais: dentro do conjunto de Mandelbrot há cópias dele em miniatura"),
        ("salario", salario, 5.6, "Meu salário no fim do mês: o tapete de Sierpinski, que perde 1/9 a cada etapa"),
        ("atalho", atalho, 4.8, "Peguei um atalho, com a curva de Hilbert passando por todas as casas"),
        ("crescer-leva-tempo", crescer, 4.8, "Crescer leva tempo, com uma árvore fractal ganhando galhos"),
        ("tudo-se-desdobra", papel, 4.8, "Tudo se desdobra, com a curva do dragão, feita de papel dobrado"),
        ("do-caos-a-ordem", samambaia, 4.8, "Do caos nasce a ordem: pontos sorteados formam a samambaia de Barnsley"),
    ]),
    "fisica": ("Física no dia a dia", "opostos", [
        ("gravidade", gravidade, 3.2, "Entendi a gravidade da situação: a maçã cai 1, 3, 5 e 7 partes em tempos iguais"),
        ("inercia", inercia, 2.4, "Sigo na inércia, deitado em um sofá que desliza com velocidade constante"),
        ("acao-e-reacao", reacao, 3.2, "Toda ação tem reação: a mola empurra os dois carrinhos com forças iguais e opostas"),
        ("opostos", opostos, 2.4, "Os opostos se atraem, com as linhas de campo entre uma carga positiva e uma negativa"),
        ("mesma-frequencia", sintonia, 4.8, "Estamos na mesma frequência: um diapasão faz o outro vibrar por ressonância"),
        ("tempo-relativo", tempo, 4.0, "O tempo é relativo: o relógio de luz em movimento bate mais devagar"),
        ("entropia", entropia, 4.6, "Minha casa só ganha entropia, com bolinhas arrumadas que se espalham"),
        ("sob-pressao", pressao, 4.0, "Trabalho bem sob pressão: o pistão comprime o gás e o ponteiro sobe"),
    ]),
    "fisica-do-para": ("Física do Pará", "ver-o-peso", [
        ("periodo-de-descanso", rede, 2.8, "Estou em período de descanso: a rede de 2 metros balança com período de 2,8 segundos"),
        ("olha-a-manga", manga, 3.2, "Égua, olha a manga! Caindo de 10 metros, chega a uns 50 km/h, sem contar o ar"),
        ("depois-da-chuva", chuva, 2.4, "Marca pra depois da chuva, com o sol evaporando a água do rio, a nuvem e a chuva"),
        ("pororoca", pororoca, 2.4, "Cheguei feito pororoca, a onda da maré que sobe o rio"),
        ("tacaca", tacaca, 2.4, "Trocando calor com o tacacá, servido na cuia e soltando vapor"),
        ("acai-do-grosso", acai, 4.4, "Açaí do grosso, alta viscosidade: a bolinha afunda mais devagar do que no fino"),
        ("ver-o-peso", peso, 3.2, "Fui ver o peso: um peixe na balança de mola, com P = mg"),
        ("contra-a-mare", popopo, 3.2, "Contra a maré, devagar eu chego: o barco popopô a 3 contra a água a 2 avança a 1"),
    ]),
    "santarem": ("Santarém do Pará", "mocorongo", [
        ("mocorongo", mocorongo, 1.6, "Mocorongo com orgulho: um coração batendo com o Amazonas e o Tapajós dentro"),
        ("encontro-das-aguas", encontro, 2.4, "Lado a lado, sem se misturar: o encontro das águas do Amazonas e do Tapajós"),
        ("bora-pra-alter", alter, 3.2, "Bora pra Alter? A catraia atravessa para a Ilha do Amor, em Alter do Chão"),
        ("a-praia-volta", praia, 4.8, "Calma, a praia volta em agosto: o rio cobre a areia na cheia e a devolve na seca"),
        ("tucuxi-ou-cor-de-rosa", botos, 2.4, "Tucuxi ou Cor de Rosa? Os dois botos da disputa do Sairé"),
        ("piracaia", piracaia, 2.4, "Hoje tem piracaia, com peixe assando na fogueira na beira do rio"),
        ("muiraquita", muiraquita, 2.4, "Muiraquitã pra dar sorte, o amuleto de pedra verde em forma de sapo"),
        ("perola-do-tapajos", perola, 3.2, "Pérola do Tapajós, com o pôr do sol no rio e uma canoa passando"),
    ]),
}
PACOTES.update(classicas.PACOTES)
