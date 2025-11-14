import chess
import random

def bogofish(board):
    if board.is_game_over():
        return board
    
    move = random.choice(list(board.legal_moves))
    board.push(move)
    return board

if __name__ == "__main__":
    board = chess.Board()

    for i in range(10):
        print(f"Move {i+1}")
        board = bogofish(board)
        print(board, "\n")