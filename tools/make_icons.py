#!/usr/bin/env python3
"""Génère les icônes PNG de la PWA (grappe riesling sur fond blanc).
PNG pur Python (stdlib), aucune dépendance. Usage : python3 tools/make_icons.py
Sorties : public/icons/icon-192.png, icon-512.png, apple-touch-icon.png
"""
import struct, zlib, os, math

# géométrie de la grappe en espace 512 (comme icon.svg)
BERRIES = []
rows = [[20,35,50,65,80],[27.5,42.5,57.5,72.5],[35,50,65],[42.5,57.5],[50]]
for i, r in enumerate(rows):
    for x in r:
        BERRIES.append((x*3.2+96, (34+i*17)*3.2+52, 10*3.2))  # cx, cy, r
FILL = (201, 207, 146)     # riesling : jaune pâle, reflets verts
STROKE = (180, 188, 126)
BLANC = (255, 255, 255)
GRIS_TIGE = (110, 103, 94)
VERT_FEUILLE = (143, 160, 107)
TIGE = (96+3.2*50-96, 52+3.2*24-52, 96+2*3.2+96-96)  # (x1,y1,x2,y2) approx ci-dessous
TIGE_SEG = (96+3.2*50, 52, 96+3.2*51, 52+3.2*24)
FEUILLE = (96+3.2*34, 52+3.2*13, 13*3.2, 6*3.2)  # cx, cy, rx, ry (rotation ignorée : léger arrondi)

def cercle(d, r):
    """alpha 0..1 d'un disque de rayon r à distance d (lissage 1px)."""
    return max(0.0, min(1.0, (r - d) / 1.5 + .5))

def produire(taille, chemin):
    S = 2  # suréchantillonnage
    n = taille * S
    ech = n / 512.0
    # pré-calcul des baies dans l'espace rendu
    baies = [(cx*ech, cy*ech, r*ech) for cx, cy, r in BERRIES]
    tige = (TIGE_SEG[0]*ech, TIGE_SEG[1]*ech, TIGE_SEG[2]*ech, TIGE_SEG[3]*ech)
    ep_tige = 2.5*3.2*ech
    feuille = (FEUILLE[0]*ech, FEUILLE[1]*ech, FEUILLE[2]*ech, FEUILLE[3]*ech)
    px = bytearray(n*n*3)
    idx = 0
    for y in range(n):
        fy = y + .5
        for x in range(n):
            fx = x + .5
            r_, g_, b_ = BLANC
            # tige
            x1, y1, x2, y2 = tige
            vx, vy = x2-x1, y2-y1
            L2 = vx*vx + vy*vy
            t = max(0.0, min(1.0, ((fx-x1)*vx + (fy-y1)*vy) / L2))
            dx, dy = fx-(x1+t*vx), fy-(y1+t*vy)
            d = math.sqrt(dx*dx+dy*dy)
            a = cercle(d, ep_tige/2)
            if a > 0:
                r_ = int(r_*(1-a)+GRIS_TIGE[0]*a); g_ = int(g_*(1-a)+GRIS_TIGE[1]*a); b_ = int(b_*(1-a)+GRIS_TIGE[2]*a)
            # feuille (ellipse)
            fxc, fyc, frx, fry = feuille
            d_e = math.sqrt(((fx-fxc)/frx)**2 + ((fy-fyc)/fry)**2)
            a = max(0.0, min(1.0, (1-d_e)/0.06 + .5))
            if a > 0:
                r_ = int(r_*(1-a)+VERT_FEUILLE[0]*a); g_ = int(g_*(1-a)+VERT_FEUILLE[1]*a); b_ = int(b_*(1-a)+VERT_FEUILLE[2]*a)
            # baies (l'ordre du SVG : les dernières dessinées par-dessus)
            for bx, by, br in baies:
                dx, dy = fx-bx, fy-by
                d = dx*dx + dy*dy
                if d > (br+2)*(br+2):
                    continue
                d = math.sqrt(d)
                if d < br - 1.2:
                    a = 1.0
                    c = FILL
                elif d < br:
                    a = 1.0
                    c = STROKE
                else:
                    a = cercle(d, br + .6)
                    c = STROKE
                if a > 0:
                    r_ = int(r_*(1-a)+c[0]*a); g_ = int(g_*(1-a)+c[1]*a); b_ = int(b_*(1-a)+c[2]*a)
            px[idx] = r_; px[idx+1] = g_; px[idx+2] = b_
            idx += 3
    # sous-échantillonnage 2x2
    out = bytearray(taille*taille*3)
    o = 0
    for y in range(taille):
        for x in range(taille):
            for comp in range(3):
                s = 0
                for sy in range(S):
                    for sx in range(S):
                        s += px[((y*S+sy)*n + (x*S+sx))*3 + comp]
                out[o] = s // (S*S)
                o += 1
    # PNG
    def morceau(typ, data):
        c = struct.pack(">I", len(data)) + typ + data
        return c + struct.pack(">I", zlib.crc32(typ + data) & 0xffffffff)
    ihdr = struct.pack(">IIBBBBB", taille, taille, 8, 2, 0, 0, 0)
    brut = b"".join(b"\x00" + bytes(out[y*taille*3:(y+1)*taille*3]) for y in range(taille))
    png = b"\x89PNG\r\n\x1a\n" + morceau(b"IHDR", ihdr) + morceau(b"IDAT", zlib.compress(brut, 9)) + morceau(b"IEND", b"")
    with open(chemin, "wb") as f:
        f.write(png)
    print(chemin, taille, "x", taille, "->", len(png), "octets")

if __name__ == "__main__":
    ici = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    d = os.path.join(ici, "public", "icons")
    os.makedirs(d, exist_ok=True)
    produire(512, os.path.join(d, "icon-512.png"))
    produire(192, os.path.join(d, "icon-192.png"))
    produire(180, os.path.join(d, "apple-touch-icon.png"))
