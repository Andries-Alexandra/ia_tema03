import sys

def citeste_matrice(cale_fisier):
    """Citeste matricea de distante dintr-un fisier text."""
    try:
        with open(cale_fisier, 'r') as f:
            linii = [linie.strip() for linie in f if linie.strip()]
        if not linii:
            return None, []
        n = int(linii[0])
        matrice = [[int(x) for x in linii[i + 1].split()] for i in range(n)]
        return n, matrice
    except Exception as e:
        print(f"Eroare la citirea fisierului: {e}")
        sys.exit(1)