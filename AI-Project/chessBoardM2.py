import chess
import random

# evalution
def Evaluation (board) :
    pices_values={
        chess.PAWN : 1 ,
        chess.KNIGHT : 2 ,
        chess.BISHOP : 2 ,
        chess.ROOK : 5 ,
        chess.QUEEN : 8 ,
        chess.KING : 0 
    }
    score = 0 
    for piece_type in pices_values :
        score += len(board.pieces(piece_type,chess.WHITE))*pices_values[piece_type]
        score -= len(board.pieces(piece_type,chess.BLACK))*pices_values[piece_type]

    center_squares = [chess.D4 , chess.D5 ,chess.E4,chess.E5]
    for square in center_squares :
        if board.piece_at(square) is not None :
            if board.piece_at(square).color == chess.WHITE :
                score +=0.5
            else :
                score -=0.5
    return score
# alpha & beta 
def alpha_beta (board,maxDepth,currentDepth, isMaxPlayer , alpha , beta , nodesPerDepth , pruningNode):
    level = maxDepth - currentDepth
    if level in nodesPerDepth:
        nodesPerDepth[level] +=1
    else:
        nodesPerDepth[level]=1

    if currentDepth ==0 :
        return Evaluation(board),nodesPerDepth , pruningNode 
    
    if isMaxPlayer :
        best_score = float ('-inf')
        for legalMove in board.legal_moves:
            board.push(legalMove)
            node_score, nodesPerDepth , pruningNode = alpha_beta(board, maxDepth, currentDepth-1, False, alpha, beta, nodesPerDepth , pruningNode)
            best_score = max(best_score, node_score)
            board.pop()
            alpha = max(alpha, best_score)
            if beta <= alpha:
                pruningNode += 1
                break
        return best_score, nodesPerDepth , pruningNode
    else:
        best_score = float ('inf')
        for legal_move in board.legal_moves:
            board.push(legal_move)
            node_score, nodesPerDepth , pruningNode = alpha_beta(board, maxDepth, currentDepth - 1, True, alpha, beta, nodesPerDepth , pruningNode )
            best_score = min(best_score, node_score)
            board.pop()
            beta = min(beta, best_score)
            if beta <= alpha:
                pruningNode += 1
                break
        return best_score, nodesPerDepth , pruningNode

# Alpha_Beta Agent 
def alpha_beta_Agent (board , Depth):
    alpha = float ('-inf')
    beta = float ('inf')
    best_score =float ('-inf')
    best_move = None
    pruningNode = 0
    nodePerDepth = {}
    for move in board.legal_moves:
        board.push(move)
        score , nodePerDepth , pruningNode  = alpha_beta(board, Depth , Depth-1 ,False , alpha ,beta , nodePerDepth , pruningNode ) 
        board.pop()
        if score > best_score:
            best_score = score
            best_move = move
            alpha = max (alpha , best_score)
   
    return best_move , pruningNode
# Random Agent
def RandomAgent(board):
    moves_AI = list(board.legal_moves)
    Agent_move = random.choice(moves_AI)
    return Agent_move
board = chess.Board() 
# main
while not board.is_game_over():
    print(board , "\n" ) 
    if board.turn == chess.WHITE:
        move , pruningNode= alpha_beta_Agent(board , Depth = 4 )
    else :
        move = RandomAgent(board)
    board.push(move)
print (board) 
if board.is_checkmate():
    if board.turn == chess.WHITE:
        print("Checkmate! Black wins.")
    else:
        print("Checkmate! White wins ")
print(" THE GAME IS OVER")
print("Number of pruningNode")