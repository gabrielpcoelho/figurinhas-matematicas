"""Confere as contas dos desenhos e, nas figurinhas já geradas, os limites do WhatsApp. python3 conferir.py"""
import cmath, math, random, re, sys
from fractions import Fraction as F
from itertools import permutations
from math import comb, dist, factorial
from PIL import Image
import classicas, pacotes as N
from gerar import SAIDA

C = {}
C["Mega-Sena: C(60, 6)"] = comb(60, 6) == 50_063_860
C["0,999... = 1"] = F(9, 10) / (1 - F(1, 10)) == 1
C["1 + 3 + 5 + 7 = 16"] = 1 + 3 + 5 + 7 == 16 and all(sum(max(i, j) == k for i in range(4) for j in range(4)) == 2 * k + 1 for k in range(4))
p = N.pol(0, 0, 1, -45); C["tangente perpendicular ao raio"] = abs(p[0] - p[1]) < 1e-12
q = classicas.fib_quadrados(); C["Fibonacci cobre 21 x 13"] = len({(x + i, y + j) for x, y, s, _ in q for i in range(s) for j in range(s)}) == 21 * 13 == sum(s * s for *_, s, _ in q)
C["natal: 2027 é primo"] = all(2027 % d for d in range(2, 46))  # 46² > 2027
C["natal: árvore é o triângulo de Pascal"] = N.linhas_pascal(6) == [[comb(n, k) for k in range(n + 1)] for n in range(6)]
C["natal: amigo secreto, 63% (5 ou mais pessoas)"] = all(round(100 * sum(any(i == x for i, x in enumerate(q)) for q in permutations(range(n))) / factorial(n)) == 63 for n in range(5, 9))
C["natal: sorteios"] = all(sorted(q) == list(range(5)) for q in N.SORTEIOS) and [any(i == x for i, x in enumerate(q)) for q in N.SORTEIOS] == [True, True, False]
def lados(p): return [dist(a, b) for a, b in zip(p, p[1:] + p[:1])]
C["natal: floco de Koch"] = all(len(lados(N.koch(n))) == 3 * 4**n and max(lados(N.koch(n))) - min(lados(N.koch(n))) < 1e-9
                                and abs(sum(lados(N.koch(n))) / sum(lados(N.koch(0))) - (4/3)**n) < 1e-9 for n in range(5))
C["ano-novo: 1,01 elevado a 365"] = N.virgula(1.01**365) == "37,8"
C["ano-novo: 45 brindes"] = comb(10, 2) == 45 == sum(range(1, 10))
h = N.hilbert(4); C["fractais: Hilbert passa por todas as casas"] = len(h) == len(set(h)) == 256 and all(0 <= v < 16 for q in h for v in q) and all(dist(a, b) == 1 for a, b in zip(h, h[1:])) and (h[0], h[-1]) == ((0, 0), (15, 0))
d = [(round(x), round(y)) for x, y in N.dragao(8, 90)]
C["fractais: dragão não repete trecho"] = len({frozenset(q) for q in zip(d, d[1:])}) == 256 and all(dist(a, b) == 1 for a, b in zip(d, d[1:]))
q = [(0, 0)]
for k in range(1, 5): q = N.tapete(q); C[f"fractais: tapete, etapa {k}"] = len(set(q)) == 8**k and all(0 <= v < 3**k for c in q for v in c)
m = -1.7548776662; C["fractais: miniatura do Mandelbrot"] = abs(m**3 + 2*m**2 + m + 1) < 1e-8 and abs(m - N.ALVO) < .078 / 2
C["fractais: resta 62%"] = [round(100 * (8/9)**k) for k in range(5)] == [100, 89, 79, 70, 62]
# Física: queda, velocidades na ação e reação, relógio de luz, linhas de campo e gás
C["física: queda em 1, 3, 5, 7"] = [16 * (b - a) for a, b in zip(N.QUEDA, N.QUEDA[1:])] == [1, 3, 5, 7]
r = N.reacao(2.3); caixas = [float(x) for x in re.findall(r'<rect x="([\d.]+)"', r)]
C["física: o carrinho leve anda o dobro"] = abs((128 - caixas[0]) - 2 * (caixas[1] - 288)) < .02 and caixas[1] > 288
gama = 1 / (1 - N.BETA**2) ** .5; c = N.ALT / N.TIQUE
C["física: relógio de luz"] = abs(gama - 2) < 1e-9 and abs(dist((0, 0), (N.BETA * c * N.TIQUE * gama, N.ALT)) - c * N.TIQUE * gama) < 1e-9 and round(100 * N.BETA) == 87
def fluxo(x, y): return (x + N.CARGA) / dist((x, y), (-N.CARGA, 0)) - (x - N.CARGA) / dist((x, y), (N.CARGA, 0))  # constante em cada linha de campo
C["física: linhas de campo"] = all(max(f) - min(f) < .02 and dist(p[-1], (N.CARGA, 0)) <= 30 for p in N.LINHAS for f in [[fluxo(*q) for q in p]])
C["física: pressão vezes volume constante"] = (N.pressao_v(0), N.pressao_v(2)) == (104, 208)
C["física: gás dentro da casa"] = all(112 <= N.vaivem(x + 130 * k / 10 * math.cos(g), 112, 400) <= 400 for x, y, g, _ in N.GAS for k in range(40))
C["Pará: rede de 2 m, período de 2,8 s"] = N.virgula(N.periodo(2) * (1 + math.radians(N.BALANCO)**2 / 16)) == "2,8"  # com a correção da amplitude
C["Pará: manga de 10 m, 50 km/h"] = round(N.kmh(10)) == 50 and round((2 * 10 / 9.8) ** .5, 2) == 1.43
C["Pará: barco contra a maré"] = N.BARCO - N.MARE == 1
n = [N.nivel(m) for m in range(12)]; C["Santarém: cheia em maio, seca em novembro"] = N.MESES[n.index(max(n))] == "MAI" and N.MESES[n.index(min(n))] == "NOV" and len(N.MESES) == 12
# Gatinhos: espiral, cauda, queda do copo e ângulos da orelha
J = N.gatinhos; q = J.espiral(); a = [x[5] for x in q]
C["gatinhos: quadrados de Fibonacci"] = [round(x[2] / (440 / 21)) for x in q][::-1] == [1, 1, 2, 3, 5, 8, 13] or [round(x[2] / (440 / 21)) for x in q] == [1, 1, 2, 3, 5, 8, 13]
C["gatinhos: espiral sem salto"] = all(min(dist(x, y) for x in (u[0], u[-1]) for y in (v[0], v[-1])) < 1e-6 for u, v in zip(a, a[1:]))
A, comp, per = J.ONDA; C["gatinhos: a cauda é uma senoide que anda"] = all(q1 < 1e-9 for q1 in [abs(J.cauda_onda(x, t) - J.cauda_onda(x + comp * .5, t + per * .5)) for x in range(150, 470, 9) for t in (0, .7, 1.9)])
y = [J.copo(k / 8)[1] for k in range(9)]; x = [J.copo(k / 8)[0] for k in range(9)]
C["gatinhos: o copo cai em parábola"] = len({round(y[k + 1] - 2 * y[k] + y[k - 1], 6) for k in range(1, 8)}) == 1 == len({round(v - u, 6) for u, v in zip(x, x[1:])}) and y[-1] > y[0]
o = J.ORELHA; C["gatinhos: ângulos da orelha somam 180°"] = abs(sum(math.degrees(math.acos(((p[0]-r[0])*(s[0]-r[0]) + (p[1]-r[1])*(s[1]-r[1])) / dist(p, r) / dist(s, r))) for p, r, s in ((o[0], o[1], o[2]), (o[1], o[2], o[0]), (o[2], o[0], o[1]))) - 180) < 1e-9
geradas = 0
for pid, (_, _, figs) in N.PACOTES.items():
    C[f"{pid}: de 3 a 30 figurinhas"] = 3 <= len(figs) <= 30
    for n, desenho, d, alt in figs:
        C[f"{n}: desenha sem erro"] = all("<" in (desenho(d * k / 8) if d else desenho()) for k in range(8 if d else 1))
        C[f"{n}: texto alternativo"] = 0 < len(alt) <= 125
        a = SAIDA / pid / f"{n}.webp"
        if not a.exists(): continue
        geradas += 1; im = Image.open(a); quadros = getattr(im, "n_frames", 1); ms = 0; margem = True
        for k in range(quadros):
            im.seek(k); im.load(); ms += im.info.get("duration", 0); b = im.convert("RGBA").getchannel("A").getbbox(); margem &= min(b[0], b[1], 512 - b[2], 512 - b[3]) >= 4
        C[f"{n}: tamanho"] = im.size == (512, 512) and a.stat().st_size <= (500_000 if d else 100_000)
        C[f"{n}: animação"] = (quadros > 1 and 0 < ms <= 10_000) if d else quadros == 1
        C[f"{n}: margem"] = margem
ruins = [k for k, v in C.items() if not v]
print(f"{len(C) - len(ruins)} de {len(C)} conferências certas; {geradas} figurinhas geradas conferidas", *ruins, sep="\n  " if ruins else " ")
sys.exit(bool(ruins))
