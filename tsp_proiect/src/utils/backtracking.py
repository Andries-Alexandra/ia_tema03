import sys

def rezolva_tsp_backtracking(n, matrice):
    """
    Rezolva Problema Comis-Voiajorului folosind tehnica Backtracking.
    
    Args:
        n (int): Numarul de orase.
        matrice (list): Matricea de distante intre orase.
        
    Returns:
        tuple: (traseu_optim, cost_minim)
    """
    # Folosim un dictionar pentru a stoca rezultatele si a evita variabilele globale
    res = {
        "cost_minim": sys.maxsize,
        "traseu_optim": []
    }

    def _backtrack(oras_curent, vizitat, traseu, cost_acumulat):
        # Daca am vizitat toate orasele
        if len(traseu) == n:
            # Adaugam distanta inapoi la orasul de start (0)
            cost_total = cost_acumulat + matrice[oras_curent][traseu[0]]
            if cost_total < res["cost_minim"]:
                res["cost_minim"] = cost_total
                res["traseu_optim"] = traseu[:]
            return

        # Incercam sa mergem in fiecare oras vecin
        for urmator in range(n):
            if not vizitat[urmator]:
                cost_nou = cost_acumulat + matrice[oras_curent][urmator]
                
                # Prunere (Branch & Bound): daca deja am depasit costul minim, abandonam ramura
                if cost_nou < res["cost_minim"]:
                    vizitat[urmator] = True
                    traseu.append(urmator)
                    
                    _backtrack(urmator, vizitat, traseu, cost_nou)
                    
                    # Revenire (Backtrack)
                    traseu.pop()
                    vizitat[urmator] = False

    # Initializam structurile de date
    vizitat = [False] * n
    vizitat[0] = True # Incepem din orasul 0
    
    _backtrack(0, vizitat, [0], 0)
    
    return res["traseu_optim"], res["cost_minim"]