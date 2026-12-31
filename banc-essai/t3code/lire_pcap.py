"""Liste, à partir d'une capture tcpdump, les noms cherchés (DNS) et les serveurs joints (nom annoncé en TLS), avec les octets envoyés.

Usage : python3 -I lire_pcap.py capture.pcap
Aucun contenu n'est déchiffré : seuls les noms et les volumes sont lus.
"""
import collections
import struct
import sys


def paquets(chemin):
    d = open(chemin, "rb").read()
    lien = struct.unpack("<I", d[20:24])[0]
    i = 24
    while i + 16 <= len(d):
        _, _, n, _ = struct.unpack("<IIII", d[i:i + 16])
        yield lien, d[i + 16:i + 16 + n]
        i += 16 + n


def ip(lien, p):
    saut = {1: 14, 113: 16, 276: 20, 101: 0}[lien]
    p = p[saut:]
    if not p or p[0] >> 4 != 4:
        return None
    ihl = (p[0] & 15) * 4
    total = struct.unpack(">H", p[2:4])[0]
    return p[9], ".".join(map(str, p[12:16])), ".".join(map(str, p[16:20])), p[ihl:total or len(p)]


def sni(t):
    if len(t) < 44 or t[0] != 22 or t[5] != 1:
        return None
    try:
        i = 43
        i += 1 + t[i]
        i += 2 + struct.unpack(">H", t[i:i + 2])[0]
        i += 1 + t[i]
        fin = i + 2 + struct.unpack(">H", t[i:i + 2])[0]
        i += 2
        while i < fin:
            typ, n = struct.unpack(">HH", t[i:i + 4])
            if typ == 0:
                return t[i + 9:i + 4 + n].decode()
            i += 4 + n
    except (IndexError, struct.error, UnicodeDecodeError):
        return None


def question(u):
    if len(u) < 17 or u[2] & 0x80:
        return None
    i, mots = 12, []
    while i < len(u) and u[i]:
        mots.append(u[i + 1:i + 1 + u[i]].decode("latin1"))
        i += 1 + u[i]
    return ".".join(mots)


dns, noms, octets, vus = collections.Counter(), {}, collections.Counter(), set()
for lien, p in paquets(sys.argv[1]):
    r = ip(lien, p)
    if not r:
        continue
    proto, src, dst, c = r
    if proto == 17 and dst == "127.0.0.11":
        q = question(c[8:])
        if q:
            dns[q] += 1
    elif proto == 6 and not dst.startswith("127."):
        sp, dp, seq = struct.unpack(">HHI", c[:8])
        charge = c[(c[12] >> 4) * 4:]
        flux = (src, sp, dst, dp)
        if not charge or (flux, seq) in vus:
            continue
        vus.add((flux, seq))
        n = sni(charge)
        if n:
            noms[flux] = n
        if dp in (80, 443):
            octets[flux] += len(charge)
print("noms cherchés (DNS) :")
for n, k in sorted(dns.items()):
    print(f"  {n}  ({k})")
par = collections.defaultdict(lambda: [0, 0])
for flux, n in octets.items():
    nom = noms.get(flux, f"{flux[2]}:{flux[3]} (nom non annoncé)")
    par[nom][0] += 1
    par[nom][1] += n
print("serveurs joints en HTTPS ou HTTP (connexions, octets envoyés, chiffrement compris) :")
for n, (k, o) in sorted(par.items()):
    print(f"  {n}  {k} connexion(s)  {o} octets")
if not par:
    print("  aucun")
