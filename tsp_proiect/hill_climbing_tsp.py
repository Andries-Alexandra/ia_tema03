import random
from simpleai.search import SearchProblem, hill_climbing_random_restarts

class TSPSearchProblem(SearchProblem):
    def __init__(self, n, matrice):
        self.n = n
        self.matrice = matrice
        super().__init__(initial_state=list(range(n)))

    def actions(self, state):
        actions = []
        for i in range(1, self.n):
            for j in range(i + 1, self.n):
                actions.append((i, j))
        return actions

    def result(self, state, action):
        new_state = list(state)
        i, j = action
        new_state[i], new_state[j] = new_state[j], new_state[i]
        return tuple(new_state)

    def value(self, state):
        cost = 0
        for i in range(len(state) - 1):
            cost += self.matrice[state[i]][state[i+1]]
        cost += self.matrice[state[-1]][state[0]] 
        return -cost

    def generate_random_state(self):
        state = list(range(self.n))
        random.shuffle(state)
        return tuple(state)

def rezolva_tsp_hc(n, matrice, reporniri=10):
    problem = TSPSearchProblem(n, matrice)
    result = hill_climbing_random_restarts(problem, restarts_limit=reporniri)
    return list(result.state), -result.value