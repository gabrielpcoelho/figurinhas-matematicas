"""Pacotes "Respostas exatas" (paradas) e "Matemática animada"."""
import json, math
from motor import *
from motor import AQUI

# ------------------------------------------------------------------ paradas
def bom_dia():
    cx, cy = 256, 262
    s = ''.join(L([pol(cx, cy, 134, g), pol(cx, cy, 186 if g % 60 == 30 else 206, g)], AM, 15) for g in range(0, 181, 30) if 0 < g < 180)
    s += f'<path d="M{cx-105},{cy}A105,105 0 0 1 {cx+105},{cy}Z" fill="{AM}"/>'
    onda = [(x, 290 - 17 * math.sin(2 * pi * (x - 40) / 144)) for x in range(40, 473, 4)]
    return s + L(onda, AG, 15) + T('BOM DIA', 424, 112)
def cqd():
    return T('C.Q.D.', 212, 170, AM) + T('COMO QUERÍAMOS', 292, 60) + T('DEMONSTRAR', 362, 60, BR, 226, 380) + '<rect x="428" y="318" width="44" height="44" fill="%s"/>' % AM
def sentido():
    return seta(70, 262, 442, 74, AG, 24, 72) + C(70, 262, 20, BR) + T('FAZ TODO', 352, 78) + T('SENTIDO', 446, 104, AM)
def tangente():
    cx, cy, r = 190, 180, 122; px, py = pol(cx, cy, r, -45); k = 1 / math.sqrt(2)
    s = C(cx, cy, r, MED, BR, 13) + L([(cx, cy), (px, py)], LI, 9)
    q = 24 * k; s += L([(px - q, py - q), (px, py - 2 * q), (px + q, py - q)], LI, 7)
    s += L([(px - 62 * k, py + 62 * k), (px, py)], AM, 17) + seta(px, py, px + 250 * k, py - 250 * k, AM, 17, 56) + C(cx, cy, 9, BR) + C(px, py, 17, CO)
    return s + T('SAIU PELA', 400, 62) + T('TANGENTE', 474, 84, AM)
def volta360():
    cx, cy, r = 256, 172, 128
    s = L([pol(cx, cy, r, 90 - g) for g in range(0, 337, 3)], AG, 24)
    x, y = pol(cx, cy, r, 90); s += L([(x + 2, y), (x - 50, y - 36), (x - 50, y + 36)], AG, 8, AG, True) + C(x + 8, y, 19, AM)
    return s + T('360°', 200, 88, AM, 264, 190) + T('VOLTOU AO', 396, 72) + T('MESMO LUGAR', 468, 72, AM)
def grau():
    cx, cy, r = 256, 252, 200
    s = f'<path d="M{cx-r},{cy}A{r},{r} 0 0 1 {cx+r},{cy}Z" fill="{AM}" stroke="{AM}" stroke-width="12" stroke-linejoin="round"/>'
    s += f'<path d="M{cx-88},{cy-22}A88,88 0 0 1 {cx+88},{cy-22}Z" fill="{RX}"/>'
    for g in range(10, 171, 10): s += L([pol(cx, cy, 190, g), pol(cx, cy, 154 if g % 30 == 0 else 170, g)], RX, 7 if g % 30 == 0 else 5)
    s += L([(cx, cy - 8), pol(cx, cy, 184, 60)], CO, 12) + C(cx, cy - 8, 17, CO)
    return s + T('CONCORDO', 346, 90) + T('EM NÚMERO E GRAU', 408, 60, AM)
def chance():
    s = ''
    for i, (n, c) in enumerate(zip(['04', '05', '30', '33', '41', '52'], [AM, AG, CO, VE, LI, BR])):
        x = 71 + 74 * i; s += C(x, 108, 34, c) + T(n, 121, 36, RX, x, 60)
    return s + T('CHANCE DE EU IR', 220, 60) + T('1 EM', 296, 68, AG) + T('50.063.860', 386, 90, AM)
def dizima():
    return T('0,999...', 190, 130, AM) + T('= 1', 316, 130, AG) + T('DÁ NO MESMO', 404, 72)

# ------------------------------------------------------------------ animadas: f(t) com t em segundos; t = 0 é o desenho completo
D = json.loads((AQUI / 'dados/circulos.json').read_text())
def serie(q, u, n=999):
    x, y = q['c0']; ps = [(x, y)]
    for k, a, b in q['c'][:n]:
        c, s = math.cos(2 * pi * k * u), math.sin(2 * pi * k * u); x += a * c - b * s; y += a * s + b * c; ps.append((x, y))
    return ps
CONT = [serie(D, i / 360)[-1] for i in range(361)]
PART = {n: [serie(q, i / 200)[-1] for i in range(200)] for n, q in D['partes'].items()}
def natal(t):
    INK = '#100B26'; cores = [AM, CO, AG, LI]; s = L(PART['tronco'], INK, 24, INK, True) + L(PART['tronco'], '#A8693F', 2, '#A8693F', True)
    for k, yt, yb, w, m in [(2, -100, 450, 440, 4), (1, -340, 165, 350, 3), (0, -520, -115, 255, 2)]:
        s += L(PART[f'copa{k}'], INK, 34, INK, True) + L(PART[f'copa{k}'], '#23804F', 8, '#23804F', True)
        for lado in (1, -1):
            for i in range(1, m): s += L([(0, yt + (yb - yt) * i / m), (lado * w * i / m, yb)], cores[i - 1], 13)
            for i in range(m):
                pisca = (int(t * 2.5) + i + k) % 2; x = lado * w * (i + 1) / m
                s += C(x, yb + 40, 50, cores[i], INK, 11) + (C(x - 17, yb + 22, 11, '#FFFFFF') if pisca else '')
    s += L(PART['estrela'], INK, 46, INK, True) + L(PART['estrela'], AM, 22, AM, True)
    op = 1 - suave((t - 1.2) / .4) * .72 + suave((t - 5.6) / .4) * .72
    s = G(s, f'opacity="{op:.3f}"')
    if 1.4 < t < 6:
        u = min(1, (t - 1.6) / 4); u = max(0, u); n = int(360 * u); a = 1 - suave((t - 5.6) / .4)
        ps = serie(D, u); b = L(CONT[:n + 1] + [ps[-1]], AM, 20)
        for i in range(12): b += C(*ps[i], math.hypot(*D['c'][i][1:]), 'none', cores[(3 + i) % 4], 7)
        s += G(b + L(ps, BR, 9) + C(*ps[-1], 26, CO), f'opacity="{a:.3f}"')
    return G(s, 'transform="translate(256 212) scale(.268)"') + T('FELIZ NATAL', 476, 84, AM)
def pitagoras(t):
    c = 164; A, B = (174, 214), (174 + c, 214); th = math.radians(33 + 24 * (.5 - .5 * math.cos(2 * pi * t / 3.2)))
    P = (A[0] + c * math.cos(th) ** 2, A[1] - c * math.cos(th) * math.sin(th))
    def quad(p, q): n = (q[1] - p[1], p[0] - q[0]); return [p, q, (q[0] + n[0], q[1] + n[1]), (p[0] + n[0], p[1] + n[1])]
    s = ''
    for (p, q, cor, nome) in [(A, P, AM, 'a²'), (P, B, AG, 'b²'), (B, A, VE, 'c²')]:
        z = quad(p, q); d = math.dist(p, q); mx, my = sum(v[0] for v in z) / 4, sum(v[1] for v in z) / 4
        s += L(z, RX, 5, cor, True) + T(nome, my + d * .15, d * .42, RX, mx, 999)
    return G(s + L([A, P, B], BR, 7, MED, True), 'transform="translate(0 12)"') + T('BATE CERTINHO', 466, 60)
def sierp(p, n):
    if n == 0: return [p]
    a, b, c = p; m = lambda u, v: ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2)
    return sierp((a, m(a, b), m(a, c)), n - 1) + sierp((m(a, b), b, m(b, c)), n - 1) + sierp((m(a, c), m(b, c), c), n - 1)
def fractal(t):
    H = 340; W = H * 2 / math.sqrt(3); topo = ((256, 32), (256 - W / 2, 32 + H), (256 + W / 2, 32 + H)); k = 2 ** (t / 2.4)
    tri = lambda ts, cor, ex='': f'<path fill="{cor}" {ex} d="' + ''.join('M%.2f,%.2fL%.2f,%.2fL%.2f,%.2fZ' % sum(q, ()) for q in ts) + '"/>'
    ts = sierp(topo, 5); m = lambda u, v: ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2)
    furos = [(m(a, b), m(b, c), m(a, c)) for a, b, c in ts]
    s = tri(ts, AM) + tri(furos, RX, f'opacity="{k-1:.3f}"')
    return f'<clipPath id="q"><path d="M{topo[0][0]},{topo[0][1]}L{topo[1][0]},{topo[1][1]}L{topo[2][0]},{topo[2][1]}Z"/></clipPath>' + tri([topo], RX) + \
        G(G(s, f'transform="translate(256 32) scale({k:.5f}) translate(-256 -32)"'), 'clip-path="url(#q)"') + T('NÃO ACABA NUNCA', 446, 60)
def fib_quadrados():
    x, y, w, h, r = 0, 0, 21, 13, []
    for i, s in enumerate([13, 8, 5, 3, 2, 1, 1]):
        k = i % 4
        if k == 0: r.append((x + w - s, y, s, k)); w -= s
        elif k == 1: r.append((x, y, s, k)); y += s; h -= s
        elif k == 2: r.append((x, y, s, k)); x += s; w -= s
        else: r.append((x, y + h - s, s, k)); h -= s
    return r
def fibonacci(t):
    e = 440 / 21; qs = fib_quadrados()[::-1]; cores = [BR, LI, CO, VE, AG, LI, MED]; s = arc = ''
    p = 99 if t < 1 else (t - 1) / 3.2 * 7
    for i, (x, y, l, k) in enumerate(qs):
        u = suave(p - i)
        if u <= 0: continue
        X, Y, S = 36 + e * x, 62 + e * y, e * l; cx, cy = [(X, Y + S), (X + S, Y + S), (X + S, Y), (X, Y)][k]; a0 = 90 * k
        v = suave((p - i) * 2.5); m = S * (1 - v) / 2; s += f'<rect x="{X+m:.2f}" y="{Y+m:.2f}" width="{S*v:.2f}" height="{S*v:.2f}" fill="{cores[i]}" stroke="{RX}" stroke-width="4"/>'
        if l > 1: s += T(str(l), Y + S / 2 + S * .13 * v, S * .36 * v, BR if cores[i] == MED else RX, X + S / 2, 999)
        arc += L([pol(cx, cy, S, a0 + 90 - 90 * u * j / 24) for j in range(25)], AM, 11)
    return f'<rect x="36" y="62" width="440" height="{13*e:.1f}" fill="{RX}"/>' + s + arc.replace(f'stroke="{AM}" stroke-width="11"', f'stroke="{RX}" stroke-width="19"') + arc + T('TUDO SE ENCAIXA', 412, 60)
def seno(t):
    cx, cy, r = 122, 160, 88; a = 2 * pi * t / 2.4; px, py = cx + r * math.cos(a), cy - r * math.sin(a); x0 = 236
    s = L([(x0, cy), (476, cy)], LI, 5) + C(cx, cy, r, MED, BR, 11) + L([(cx, cy), (px, py)], CO, 11)
    s += L([(x, cy - r * math.sin(a - 2 * pi * (x - x0) / 160)) for x in range(x0, 477, 3)], AG, 15)
    s += L([(px, py), (x0, py)], AM, 6, extra='stroke-dasharray="4 13"') + C(px, py, 17, AM) + C(x0, py, 17, AM) + C(cx, cy, 9, BR)
    return s + T('A VIDA TEM', 346, 62) + T('ALTOS E BAIXOS', 414, 62, AM)
def impares(t):
    e, x0, y0 = 72, 112, 34; cores = [AM, AG, CO, VE]; p = 99 if t < 1 else (t - 1) / .75; s = f'<rect x="{x0}" y="{y0}" width="288" height="288" rx="10" fill="{RX}"/>'
    for i in range(4):
        for j in range(4):
            n = max(i, j); u = suave((p - n) * 1.8); m = e * (1 - u) / 2
            if u > 0: s += f'<rect x="{x0+e*j+m+3:.1f}" y="{y0+e*i+m+3:.1f}" width="{max(0,e*u-6):.1f}" height="{max(0,e*u-6):.1f}" rx="{9*u:.1f}" fill="{cores[n]}"/>'
    conta = '<tspan fill="%s"> + </tspan>'  % BR
    conta = conta.join(f'<tspan fill="{cores[i]}" opacity="{1 if p > i else .25}">{2*i+1}</tspan>' for i in range(4)) + f'<tspan fill="{BR}" opacity="{1 if p > 3.6 else .25}"> = 16</tspan>'
    return s + T(conta, 386, 56) + T('PASSO A PASSO', 452, 62, AM)

PACOTES = {
 'respostas-exatas': ('Respostas exatas', 'bom-dia', [
   ('bom-dia', bom_dia, 0, 'Bom dia, com meio sol e raios de 30 em 30 graus sobre uma senoide'),
   ('cqd', cqd, 0, 'C.Q.D., como queríamos demonstrar'),
   ('faz-todo-sentido', sentido, 0, 'Faz todo sentido, com uma seta de vetor'),
   ('saiu-pela-tangente', tangente, 0, 'Saiu pela tangente, com um círculo e a reta tangente'),
   ('mudou-360-graus', volta360, 0, '360 graus: voltou ao mesmo lugar'),
   ('concordo-em-grau', grau, 0, 'Concordo em número e grau, com um transferidor'),
   ('chance-de-eu-ir', chance, 0, 'Chance de eu ir: 1 em 50.063.860'),
   ('da-no-mesmo', dizima, 0, '0,999... = 1, dá no mesmo')]),
 'desenhos-vivos': ('Matemática animada', 'fractal', [
   ('feliz-natal', natal, 6.4, 'Feliz Natal, com a árvore desenhada por círculos girando'),
   ('fractal', fractal, 2.4, 'Não acaba nunca, com zoom no triângulo de Sierpinski'),
   ('altos-e-baixos', seno, 2.4, 'A vida tem altos e baixos, com um círculo que desenha a senoide'),
   ('bate-certinho', pitagoras, 3.2, 'Bate certinho, com os quadrados do teorema de Pitágoras'),
   ('tudo-se-encaixa', fibonacci, 4.8, 'Tudo se encaixa, com a espiral de Fibonacci'),
   ('passo-a-passo', impares, 4.8, 'Passo a passo: 1 + 3 + 5 + 7 = 16')])}
