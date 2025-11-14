import chess
import random

def bogofish(board):
    move = random.choice(list(board.legal_moves))
    board.push(move)
    return board

def play():
    board = chess.Board()

    for i in range(1000):
        print(f"Move {i+1}")
        print(board, "\n")
        board = bogofish(board)
        if board.is_game_over():
            break
    
    print(f"Winner: {board.result()}")

play()