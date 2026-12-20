import chess
import numpy as np

#------------------------------- Essential Variables -------------------------------#
Board = chess.Board()

White_player = True
Black_player = False
Checkmate = False

Matrix_zeros = np.zeros((8, 8), dtype=int)

pieces_value = {
    chess.PAWN: 1,
    chess.KNIGHT: 2,
    chess.BISHOP: 3,
    chess.ROOK: 4,
    chess.QUEEN: 5,
    chess.KING: 6}

#------------------------------- Matrix Class | Where IA see the game/board -------------------------------#
class Matrix:
    def __init__(self, Board, Matrix_zeros, pieces_value):
        self.Board = Board
        self.Matrix_zeros = Matrix_zeros
        self.pieces_value = pieces_value

    def update_matrix(self):
        self.Matrix_zeros.fill(0)
        for square in chess.SQUARES:
            organized_pieces = self.Board.piece_at(square)
            if organized_pieces is not None:
                row = 7 - (square // 8)
                collumn = square % 8
                value = self.pieces_value[organized_pieces.piece_type]
                if organized_pieces.color == chess.BLACK:
                    value = -value
                self.Matrix_zeros[row][collumn] = value
        return self.Matrix_zeros, self.Board

#------------------------------- The Rules | All rules here -------------------------------#
class Chess_rules:
    def __init__(self, determined_move, Board, Matrix_zeros, pieces_value):
        self.determined_move = determined_move
        self.Board = Board
        self.Matrix_zeros = Matrix_zeros
        self.pieces_value = pieces_value

    def move_by_move(self, inputs, outputs):
        determined_move = self.determined_move
        pawn_piece_proprieties = self.Board.piece_at(inputs)
        if pawn_piece_proprieties and pawn_piece_proprieties.piece_type == chess.PAWN:
            collumn = outputs // 8
            if collumn == 0 or collumn == 7:
                choose = '1'
                promotion = {'1': chess.QUEEN, '2': chess.ROOK, '3': chess.BISHOP, '4': chess.KNIGHT}
                pawn_promotion = promotion.get(choose, chess.QUEEN)
                determined_move = chess.Move(inputs, outputs, promotion=pawn_promotion)
        if determined_move in self.Board.legal_moves:
                self.Board.push(determined_move)
                Matrix_of_zeros_updated, Board_updated = (Matrix(self.Board, self.Matrix_zeros, self.pieces_value).update_matrix())
                return Matrix_of_zeros_updated, Board_updated
        else:
            print("Invalid move. Please try again.")
            return self.Matrix_zeros, self.Board

#------------------------------- Players | Black & White | Movement -------------------------------#
class Player:
    def __init__(self, Board, Matrix_zeros, piece_value, input_move_value, output_move_value):
        self.Board = Board
        self.Matrix_zeros = Matrix_zeros
        self.piece_value = piece_value
        self.input_move_value = input_move_value
        self.output_move_value = output_move_value


    def moving_pieces(self):
        determined_move = chess.Move(self.input_move_value, self.output_move_value)
        final_result_of_move = Chess_rules(determined_move, self.Board, self.Matrix_zeros, self.piece_value).move_by_move(self.input_move_value, self.output_move_value)
        Matrix_of_zeros_updated, Board_updated = final_result_of_move
        return Matrix_of_zeros_updated, Board_updated

print(Board)

#------------------------------- Loop of the Game -------------------------------#
while Checkmate == False:

    if White_player == True:
        input_move_value = int(input("White player, enter the starting square (0-63): "))
        output_move_value = int(input("White player, enter the ending square (0-63): "))
        play = Player(Board, Matrix_zeros, pieces_value, input_move_value, output_move_value).moving_pieces()
        new_matrix, new_board = play
        White_player = False
        Black_player = True
        print("-------------------Playing-------------------")
        print(new_board)
        print("-------------------Playing Matrix-------------------")
        print(Matrix_zeros)

    if Black_player == True:
        input_move_value = int(input("Black player, enter the starting square (0-63): "))
        output_move_value = int(input("Black player, enter the ending square (0-63): "))
        play = Player(Board, Matrix_zeros, pieces_value, input_move_value, output_move_value).moving_pieces()
        new_matrix, new_board = play
        boolean_move = chess.Move(input_move_value, output_move_value)
        if boolean_move in Board.legal_moves:
            White_player = True
            Black_player = False
        print("-------------------Playing-------------------")
        print(new_board)
        print("-------------------Playing Matrix-------------------")
        print(Matrix_zeros)
    
    if Board.is_checkmate():
        Checkmate = True
        print("Checkmate! Game over.")
        break
