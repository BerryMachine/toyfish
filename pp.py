import chess
import random

def bogofish(board):
    move = random.choice(list(board.legal_moves))
    board.push(move)
    return board

if __name__ == "__main__":
    board = chess.Board()

    for i in range(1000):
        print(f"Move {i+1}")
        board = bogofish(board)
        if board.is_game_over():
            break
    
    print(f"Winner: {board.result()}")
    print(board, "\n")