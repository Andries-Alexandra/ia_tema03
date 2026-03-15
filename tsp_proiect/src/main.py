import sys
import os

path = os.path.dirname(os.path.abspath(__file__))
if path not in sys.path:
    sys.path.insert(0, path)

try:
    from utils.io_utils import citeste_matrice
    from utils.backtracking import rezolva_tsp_backtracking
    from hill_climbing_tsp import rezolva_tsp_hc
    from utils.performance import ruleaza_experiment
except Exception as e:
    print(f"Eroare Import: {e}")
    sys.exit(1)

def main():
    if "--experiment" in sys.argv:
        ruleaza_experiment()
    else:
        fisier = sys.argv[1] if len(sys.argv) > 1 else "orase.txt"
        n, matrice = citeste_matrice(fisier)
        print(f"Rezultat BT: {rezolva_tsp_backtracking(n, matrice)}")
        print(f"Rezultat HC: {rezolva_tsp_hc(n, matrice)}")

if __name__ == "__main__":
    main()