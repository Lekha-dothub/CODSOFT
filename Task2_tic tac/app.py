# app.py

from flask import Flask, render_template, request, jsonify
import math
import copy

app = Flask(__name__)

HUMAN = "X"
AI = "O"

# Check winner
def check_winner(board):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for condition in win_conditions:
        a, b, c = condition
        if board[a] == board[b] == board[c] and board[a] != "":
            return board[a]

    if "" not in board:
        return "Draw"

    return None

# Minimax Algorithm
def minimax(board, depth, is_maximizing):
    result = check_winner(board)

    if result == AI:
        return 1
    elif result == HUMAN:
        return -1
    elif result == "Draw":
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == "":
                board[i] = AI
                score = minimax(board, depth + 1, False)
                board[i] = ""
                best_score = max(score, best_score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == "":
                board[i] = HUMAN
                score = minimax(board, depth + 1, True)
                board[i] = ""
                best_score = min(score, best_score)

        return best_score

# Best AI move
def best_move(board):
    best_score = -math.inf
    move = 0

    for i in range(9):
        if board[i] == "":
            board[i] = AI
            score = minimax(board, 0, False)
            board[i] = ""

            if score > best_score:
                best_score = score
                move = i

    return move

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ai_move", methods=["POST"])
def ai_move():
    data = request.json
    board = data["board"]

    move = best_move(board)
    board[move] = AI

    winner = check_winner(board)

    return jsonify({
        "move": move,
        "winner": winner
    })

if __name__ == "__main__":
    app.run(debug=True)