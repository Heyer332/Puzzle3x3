from flask import Flask, request, jsonify, send_file

app = Flask(__name__)

@app.route('/')
def home():
    return send_file('puzzle.html')

GOAL = (1,2,3,4,5,6,7,8,0)

MOVES = {
    "UP": -3,
    "DOWN": 3,
    "LEFT": -1,
    "RIGHT": 1
}

def get_neighbors(state):
    neighbors = []
    zero = state.index(0)
    row, col = divmod(zero, 3)

    for move, d in MOVES.items():
        new = list(state)
        new_pos = zero + d

        if move == "UP" and row == 0: continue
        if move == "DOWN" and row == 2: continue
        if move == "LEFT" and col == 0: continue
        if move == "RIGHT" and col == 2: continue

        new[zero], new[new_pos] = new[new_pos], new[zero]
        neighbors.append((tuple(new), move))

    return neighbors


def backtracking(state, visited, path, depth_limit=160):
    if state == GOAL:
        return path

    if len(path) > depth_limit:
        return None

    visited.add(state)

    for new_state, move in get_neighbors(state):
        if new_state not in visited:
            result = backtracking(new_state, visited, path + [move], depth_limit)
            if result:
                return result

    return None


@app.route('/solve', methods=['POST'])
def solve():
    data = request.json
    state = tuple(data['state'])

    solution = backtracking(state, set(), [])

    return jsonify({
        "solution": solution if solution else []
    })


if __name__ == '__main__':
    app.run(debug=True)