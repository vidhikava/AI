CAP_A=4
CAP_B=3

GOAL = 2

def print_state(state):
    print("jug A: ",state[0], "liters")
    print("jug B: ",state[1], "liters")
    print()

def get_neighbors(state):
    neighbors=[]
    a,b = state

    if a < CAP_A:
        neighbors.append(((CAP_A, b),"fill jug A"))

    if b < CAP_B:
        neighbors.append(((a, CAP_B),"fill jug B"))

    if a > 0:
        neighbors.append(((0,b),"empty jug A"))

    if b > 0:
        neighbors.append(((a,0),"empty jug B"))

    amount = min(a, CAP_B - b)

    if amount > 0:
        neighbors.append(
            ((a - amount, b + amount),
             "Pour jug A -> jug B")
            )

    amount = min(b, CAP_A - a)

    if amount > 0:
        neighbors.append(
            ((a + amount, b - amount),
             "Pour jug B -> jug A")
            )
    return neighbors


def dfs(start):
    stack = [(start, [] )]
    visited = set()

    while stack:
        state , path = stack.pop()

        if state in visited:
            continue

        visited.add(state)

        if state[0] == GOAL or state[1] == GOAL:
            return path + [(state, "GOAL Reached.")]

        for neighbor,action in reversed(get_neighbors(state)):

            if neighbor not in visited:
                stack.append( (neighbor,path + [ (neighbor, action) ] ) )


    return None

start = (0,0)
solution = dfs(start)

if solution:
    print("solution found in", len(solution)-1, "moves:\n")
    print("Initial stae: ")
    print_state(start)

    for state, action in solution:
        print(action)
        print_state(state)

else:
    print("No solution found.")
