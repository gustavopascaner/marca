"""Pasa las plantillas de presentación a los colores del cliente.

Las plantillas están escritas con la paleta de Gus. Cada color escrito en ellas (#rrggbb) se expresa como una mezcla de
dos colores de esa paleta (o blanco y negro) y se rehace con la misma mezcla en la paleta del cliente. Lo que no se
parece a ninguna mezcla (la piel, el agua, un amarillo) queda como está."""
import re

GUS = {'dark': '#2D2729', 'light': '#EFDED8', 'accent': '#347F70', 'accent2': '#CC736E', 'mute': '#8C817F'}
FIJOS = {'#c98a64', '#b97a56', '#f0a27f', '#2b2220', '#f3c14b', '#f5cd5d', '#fbcb50', '#f6cf6a', '#f5d328', '#f2c14e'}   # piel, pelo y soles
TOPE = 30.0

rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
hx = lambda c: '#' + ''.join(f'{max(0, min(255, round(v))):02x}' for v in c)
mezcla = lambda a, b, t: tuple(x + (y - x) * t for x, y in zip(a, b))


def _base(p):
    return {**{k: rgb(p[k]) for k in GUS}, 'blanco': (255, 255, 255), 'negro': (0, 0, 0)}


def traductor(colores):
    A, B = _base(GUS), _base(colores)
    pares = [(a, b) for a in A for b in A if a < b]
    memo = {}

    def uno(h):
        h = h.lower()
        if h not in memo:
            memo[h] = h
            if h not in FIJOS:
                c = rgb(h); mejor = (1e9, None)
                for a, b in pares:
                    d = [y - x for x, y in zip(A[a], A[b])]; n = sum(v * v for v in d) or 1
                    t = max(0, min(1, sum((c[i] - A[a][i]) * d[i] for i in range(3)) / n))
                    e = sum((c[i] - mezcla(A[a], A[b], t)[i]) ** 2 for i in range(3)) ** .5
                    if e < mejor[0]: mejor = (e, (a, b, t))
                if mejor[0] <= TOPE:
                    a, b, t = mejor[1]; memo[h] = hx(mezcla(B[a], B[b], t))
        return memo[h]
    return uno


def tenir(texto, colores):
    uno = traductor(colores)
    return re.sub(r'#[0-9a-fA-F]{6}\b', lambda m: uno(m.group(0)), texto)
