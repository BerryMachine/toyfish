# Architecture
# CNN (18, 8, 8) -> 



import chess
import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np

# (6 + 6 + turn + 4*castle + en-passant) * 8 * 8 = 1088
def board_to_tensor(board):
    tensor = torch.zeros((18, 8, 8), dtype=torch.float32)

    all_pieces = [
        (chess.PAWN, chess.WHITE), 
        (chess.KNIGHT, chess.WHITE), 
        (chess.BISHOP, chess.WHITE),
        (chess.ROOK, chess.WHITE), 
        (chess.QUEEN, chess.WHITE), 
        (chess.KING, chess.WHITE),
        (chess.PAWN, chess.BLACK), 
        (chess.KNIGHT, chess.BLACK), 
        (chess.BISHOP, chess.BLACK),
        (chess.ROOK, chess.BLACK), 
        (chess.QUEEN, chess.BLACK), 
        (chess.KING, chess.BLACK),
    ]

    shifter = np.arange(64, dtype=np.uint64)

    # Pieces
    bitboards = [board.pieces(p, c) for p, c in all_pieces]
    bb_a = np.array(bitboards, dtype=np.uint64)
    bb_b = ((bb_a[:, None] >> shifter[None, :]) & 1)
    bb_c = bb_b.reshape(12, 8, 8)
    bb_final = np.flip(bb_c, axis=1)
    tensor[0:12] = torch.from_numpy((bb_final > 0).astype(np.float32))
    
    # Castle
    if board.has_kingside_castling_rights(chess.WHITE):
        tensor[12, :, :] = 1.0
    if board.has_queenside_castling_rights(chess.WHITE):
        tensor[13, :, :] = 1.0
    if board.has_kingside_castling_rights(chess.BLACK):
        tensor[14, :, :] = 1.0
    if board.has_queenside_castling_rights(chess.BLACK):
        tensor[15, :, :] = 1.0

    # Turn
    if board.turn == chess.WHITE:
        tensor[16, :, :] = 1.0

    # En-Passant
    ep_square = board.ep_square
    if ep_square is not None:
        rank = chess.square_rank(ep_square)
        file = chess.square_file(ep_square)
        tensor[17, 7 - rank, file] = 1.0

    return tensor


class toyNN(nn.Module):
    def __init__(self, input_channels=18):
        super(toyNN, self).__init__()

        self.conv1 = nn.Conv2d(input_channels, 32, kernel_size=3, padding=1)
        self.flatten = nn.Flatten()
        self.fc1 = nn.Linear(32 * 8 * 8, 128)
        self.fc2 = nn.Linear(128, 1)
        self.tanh = nn.Tanh()

    def forward(self, x):
        x = F.relu(self.conv1(x))
        x = self.flatten(x)
        x = F.relu(self.fc1(x))
        x = self.fc2(x)
        x = self.tanh(x)
        
        return x

def test():
    model = toyNN(input_channels=18)

    # # board_to_tensor
    # fen = "rnbqkb1r/pppp1ppp/5n2/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R w KQkq - 2 3"
    # board = chess.Board(fen)
    # print(board)
    # print("\n")

    # board_tensor = board_to_tensor(board)
    # print(f"Tensor shape: {board_tensor.shape}") # Should be (18, 8, 8)
    # e4_pawn = board_tensor[0, 4, 4]
    # print(f"White Pawn (Ch 0) at e4 (tensor[0, 4, 4]): {e4_pawn}") # Should be 1.0
    # f6_knight = board_tensor[7, 2, 5]
    # print(f"Black Knight (Ch 7) at f6 (tensor[7, 2, 5]): {f6_knight}") # Should be 1.0
    # turn_plane = board_tensor[16, 0, 0] # Check any corner, should be all 1s
    # print(f"Turn (Ch 16) - 1.0 for White: {turn_plane}") # Should be 1.0
    # castling_plane = board_tensor[12, 0, 0] # Check any corner
    # print(f"White Kingside Castling (Ch 12): {castling_plane}") # Should be 1.0
    # ep_plane = board_tensor[17]
    # print(f"En Passant (Ch 17) - Sum of plane: {torch.sum(ep_plane)}") # Should be 0.0


    # # toyNN
    # dummy_batch = torch.randn(4, 18, 8, 8) # BatchSize=4
    
    # model = toyNN(input_channels=18)
    
    # print(model)
    # print("\n")

    # print(f"Input shape:  {dummy_batch.shape}")
    # model.eval() 
    # with torch.no_grad(): # We're not training, so no need to calculate gradients
    #     output = model(dummy_batch)
        
    # print(f"Output shape: {output.shape}") # Should be (4, 1)
    # print("Output scores (one per board in batch):")
    # print(output)
    
    # # Check if output is in the correct range [-1, 1]
    # print(f"\nOutput max value: {output.max().item():.4f}")
    # print(f"Output min value: {output.min().item():.4f}")
    # assert output.max() <= 1.0 and output.min() >= -1.0
    # print("\nSuccess! Output is in the [-1, 1] range.")



    return 0

def play():
    board = chess.Board()

    for i in range(1000):
        print(f"Move {i+1}")
        print(board, "\n")
        # board = bogofish(board) # CHANGE MODEL HERE
        if board.is_game_over():
            break
    
    print(f"Winner: {board.result()}")