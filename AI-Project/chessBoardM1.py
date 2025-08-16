import chess
import random

board = chess.Board()
while not board.is_game_over():
    print(board)
    Human_move = input("Enter Your Move : ")
    try:
        chessMove = chess.Move.from_uci(Human_move)
        if chessMove in board.legal_moves:
            board.push(chessMove)
            if board.is_checkmate():
                print("CheckMate!, YOU WINS")
                break 
            elif board.is_check():
                print("Check!")
        else :
             print ("Invalid Move") 
             continue   # there is already in object here
    except:
        print("Invalid Input")
        continue
    if not board.is_game_over():
        moves_AI = list(board.legal_moves)
        Agent_move = random.choice(moves_AI)
        board.push(Agent_move)
        print("agent move : ",Agent_move)
        if board.is_checkmate():
            print("checkmate!, AGENT WINS")
            break
        elif board.is_check():
            print("check!")
print("THE GAME IS OVER")