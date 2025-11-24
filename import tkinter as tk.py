import tkinter as tk
import chess

PIECE_VALUES = {
    chess.PAWN: 1,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.ROOK: 5,
    chess.QUEEN: 9,
    chess.KING: 0
}

def evaluate_board(board):
    score = 0
    for piece_type, value in PIECE_VALUES.items():
        score += len(board.pieces(piece_type, chess.WHITE)) * value
        score -= len(board.pieces(piece_type, chess.BLACK)) * value
    return score

def find_best_move(board):
    best_move = None
    if board.turn == chess.WHITE:
        best_score = -float('inf')
        for move in board.legal_moves:
            board.push(move)
            score = evaluate_board(board)
            board.pop()
            if score > best_score:
                best_score = score
                best_move = move
    else:
        best_score = float('inf')
        for move in board.legal_moves:
            board.push(move)
            score = evaluate_board(board)
            board.pop()
            if score < best_score:
                best_score = score
                best_move = move
    return best_move

class ChessApp:
    def __init__(self, master):
        self.master = master
        master.title("Simple Chess Best Move Calculator")

        self.board = chess.Board()

        self.board_label = tk.Label(master, text=self.board_unicode(), font=("Courier", 20))
        self.board_label.pack()

        self.move_button = tk.Button(master, text="Find Best Move", command=self.best_move)
        self.move_button.pack()

        self.status_label = tk.Label(master, text="", font=("Arial", 14))
        self.status_label.pack()

    def board_unicode(self):
        return self.board.unicode()

    def best_move(self):
        if self.board.is_game_over():
            self.status_label.config(text="Game over: " + self.board.result())
            return

        move = find_best_move(self.board)
        if move is None:
            self.status_label.config(text="No legal moves available.")
            return

        self.board.push(move)
        self.board_label.config(text=self.board_unicode())
        self.status_label.config(text=f"Played move: {self.board.san(move)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ChessApp(root)
    root.mainloop()
