import chess

def EvaluationSimple (board) :
    pices_values={
        chess.PAWN : 1 ,
        chess.KNIGHT : 3 ,
        chess.BISHOP : 3 ,
        chess.ROOK : 5 ,
        chess.QUEEN : 9 ,
        chess.KING : 0
    }
    score = 0 
    for piece_type in pices_values :
        score += len(board.pieces(piece_type,chess.WHITE))*pices_values[piece_type]
        score -= len(board.pieces(piece_type,chess.BLACK))*pices_values[piece_type]
    
    return score
def EvaluationOptimize (board) :
    pices_values={
        chess.PAWN : 100 ,
        chess.KNIGHT : 320 ,
        chess.BISHOP : 320 ,
        chess.ROOK : 500 ,
        chess.QUEEN : 900 ,
        chess.KING : 200000
    }
    score = 0 
    for piece_type in pices_values :
        score += len(board.pieces(piece_type,chess.WHITE))*pices_values[piece_type]
        score -= len(board.pieces(piece_type,chess.BLACK))*pices_values[piece_type]
    
    # mobility
    score += 5 *(len(list(board.legal_moves)) if board.turn == chess.WHITE else -len(list(board.legal_moves)))

    # Pawn structure (penalize doubled pawns)
    for color in [chess.WHITE, chess.BLACK]:
        pawns = board.pieces(chess.PAWN, color)
        files = [chess.square_file(sq) for sq in pawns]
        for f in set(files):
            count = files.count(f)
            if count > 1:
                if color == chess.WHITE:
                    score -= 20 * (count - 1)
                else:
                    score += 20 * (count - 1)

    # King safety
    if board.is_check():
        score += 50 if board.turn == chess.BLACK else -50


    # center squares
    center_squares = [chess.D4 , chess.D5 ,chess.E4,chess.E5]
    for square in center_squares :
            piece = board.piece_at(square)
            if piece:
                if piece.color == chess.WHITE :
                    score +=20
                else :
                    score -=20
    # neglect draw
    if board.is_stalemate() or board.is_insufficient_material() or board.can_claim_draw():
        if board.turn == chess.WHITE :
            return -5000 
        else:
            return 5000
    # checkmate 
    if board.is_checkmate():
        if board.turn == chess.WHITE :
            return -999999
        else :
            return 999999
    return score
# alpha & beta 
def alpha_beta (board,currentDepth, isMaxPlayer , alpha , beta, eval_fn):
    if currentDepth ==0 or board.is_game_over() :
        return eval_fn(board) , None
    

    best_move = None
    if isMaxPlayer :
        best_score = float ('-inf')
        for legalMove in list(board.legal_moves):
            board.push(legalMove)
            evaluation , _ = alpha_beta (board, currentDepth-1, False, alpha, beta , eval_fn)
            board.pop()
            if evaluation > best_score :
                best_score = evaluation
                best_move = legalMove
            alpha = max(alpha, evaluation)
            if beta <= alpha:
                break
        return best_score, best_move
    else:
        min_score = float ('inf')
        for legal_move in board.legal_moves:
            board.push(legal_move)
            evaluation,_  = alpha_beta(board, currentDepth - 1, True, alpha, beta , eval_fn )
            board.pop()
            if evaluation<min_score:
                min_score = evaluation
                best_move = legal_move
            beta = min(beta, evaluation)
            if beta <= alpha:
                break
        return min_score, best_move 

# Alpha_Beta Agent Simple - optimize
def alpha_beta_Agent_SImple (board , Depth):
    alpha = float ('-inf')
    beta = float ('inf')
    _,move = alpha_beta(board, Depth , board.turn == chess.WHITE , alpha ,beta , EvaluationSimple ) 
    return move

def alpha_beta_Agent_Optimize (board , Depth):
    alpha = float ('-inf')
    beta = float ('inf')
    _,move = alpha_beta(board, Depth , board.turn == chess.WHITE , alpha ,beta , EvaluationOptimize ) 
    return move


# main
board = chess.Board () 
NumberOfMove = 1
while not board.is_game_over():
    print(board , "\n" ) 
    print(f"\nMove {NumberOfMove} - {'White (Simple)' if board.turn == chess.WHITE else 'Black (Optimized)'} to move")


    if board.turn == chess.WHITE:
        move = alpha_beta_Agent_SImple(board , Depth = 3 )
    else :
        move  = alpha_beta_Agent_Optimize(board , Depth = 4)
    if move is None:
        break
    board.push(move)
    NumberOfMove +=1
print("\nFinal Board")
print (board) 
result = board.result()
print ("\nResult:", result)


if result == "1-0":
    print("Winner: White (Simple Agent)")
elif result == "0-1":
    print("Winner: Black (Optimized Agent)")
else:
    print("Game ended in a Draw")
