from aplab.solvers.brute_force import BruteForceSolver
from aplab.solvers.backtracking import BacktrackingSolver
from aplab.solvers.greedy import GreedySolver
from aplab.solvers.cp_sat import CPSATSolver

SOLVERS={'Brute Force':BruteForceSolver,'Backtracking':BacktrackingSolver,'Greedy':GreedySolver,'CP-SAT':CPSATSolver}
LIMITS={'Brute Force':24,'Backtracking':150,'Greedy':1500,'CP-SAT':500}

def solve(name,config):
    return SOLVERS[name]().solve(config)
