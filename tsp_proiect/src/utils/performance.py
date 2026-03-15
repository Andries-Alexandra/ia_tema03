import time
import random
import matplotlib.pyplot as plt
import sys
import os

# Importam functiile necesare
from utils.backtracking import rezolva_tsp_backtracking
from hill_climbing_tsp import rezolva_tsp_hc

def genereaza_instanta(n, seed=42):
    random.seed(seed)
    matrice = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dist = random.randint(1, 100)
            matrice[i][j] = matrice[j][i] = dist
    return matrice

def ruleaza_experiment():
    print("Incepere experiment... Te rog asteapta.")
    n_bt = [5, 7, 8, 10, 12]
    n_hc = [5, 7, 8, 10, 12, 15, 20, 30]
    
    timpi_bt = []
    timpi_hc = []

    for n in n_bt:
        m = genereaza_instanta(n)
        start = time.perf_counter()
        rezolva_tsp_backtracking(n, m)
        timpi_bt.append(time.perf_counter() - start)

    for n in n_hc:
        m = genereaza_instanta(n)
        start = time.perf_counter()
        rezolva_tsp_hc(n, m, reporniri=5)
        timpi_hc.append(time.perf_counter() - start)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    ax1.plot(n_bt, timpi_bt, 'ro-', label='Backtracking')
    ax1.plot(n_hc, timpi_hc, 'bs-', label='Hill Climbing')
    ax1.set_title("Scara Liniara")
    ax1.legend()
    
    ax2.semilogy(n_bt, timpi_bt, 'ro-', label='Backtracking')
    ax2.semilogy(n_hc, timpi_hc, 'bs-', label='Hill Climbing')
    ax2.set_title("Scara Logaritmica")
    ax2.legend()

    plt.tight_layout()
    plt.savefig("comparare_performanta.png")
    print("Graficul a fost salvat ca 'comparare_performanta.png'!")