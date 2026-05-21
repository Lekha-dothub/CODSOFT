// static/script.js

const cells = document.querySelectorAll(".cell");
const statusText = document.getElementById("status");

let board = ["", "", "", "", "", "", "", "", ""];
let gameOver = false;

cells.forEach(cell => {
    cell.addEventListener("click", playerMove);
});

function playerMove(event) {
    if (gameOver) return;

    const index = event.target.dataset.index;

    if (board[index] !== "") return;

    board[index] = "X";
    event.target.textContent = "X";

    checkResult();

    if (!gameOver) {
        aiMove();
    }
}

function aiMove() {
    fetch("/ai_move", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ board: board })
    })
    .then(response => response.json())
    .then(data => {

        const move = data.move;

        board[move] = "O";
        cells[move].textContent = "O";

        if (data.winner) {
            endGame(data.winner);
        }
    });
}

function checkResult() {
    const winPatterns = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ];

    for (let pattern of winPatterns) {
        let [a,b,c] = pattern;

        if (
            board[a] &&
            board[a] === board[b] &&
            board[a] === board[c]
        ) {
            endGame(board[a]);
            return;
        }
    }

    if (!board.includes("")) {
        endGame("Draw");
    }
}

function endGame(winner) {
    gameOver = true;

    if (winner === "Draw") {
        statusText.textContent = "It's a Draw!";
    } else {
        statusText.textContent = winner + " Wins!";
    }
}

function restartGame() {
    board = ["", "", "", "", "", "", "", "", ""];
    gameOver = false;

    statusText.textContent = "";

    cells.forEach(cell => {
        cell.textContent = "";
    });
}