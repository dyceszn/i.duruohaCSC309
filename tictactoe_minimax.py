import math

X = "X"  # AI
O = "O"  # Human
EMPTY = " "

def print_board(board):
    print()
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6:
            print("---+---+---")
    print()

def print_reference_board():
    print("Board positions:")
    print()
    print(" 0 | 1 | 2 ")
    print("---+---+---")
    print(" 3 | 4 | 5 ")
    print("---+---+---")
    print(" 6 | 7 | 8 ")
    print()

def check_winner(board):
    win_patterns = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # cols
        [0, 4, 8], [2, 4, 6]  # diagonals
    ]
    for a, b, c in win_patterns:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None

def is_full(board):
    return all(cell != EMPTY for cell in board)

def minimax(board, is_maximizing, alpha, beta):
    """
    Minimax algorithm with Alpha-Beta pruning.
    
    Args:
        board: List of 9 cells representing the board
        is_maximizing: True if AI's turn (maximizing), False if human's turn (minimizing)
        alpha: Best score found so far for maximizing player
        beta: Best score found so far for minimizing player
    
    Returns:
        Score: 1 for AI win, -1 for human win, 0 for draw
    """
    winner = check_winner(board)
    
    if winner == X:
        return 1
    if winner == O:
        return -1
    if is_full(board):
        return 0
    
    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = X
                score = minimax(board, False, alpha, beta)
                board[i] = EMPTY
                best_score = max(best_score, score)
                alpha = max(alpha, best_score)
                
                # Alpha-Beta pruning
                if beta <= alpha:
                    break
        
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = O
                score = minimax(board, True, alpha, beta)
                board[i] = EMPTY
                best_score = min(best_score, score)
                beta = min(beta, best_score)
                
                # Alpha-Beta pruning
                if beta <= alpha:
                    break
        
        return best_score

def best_ai_move(board):
    """
    Find the best move for the AI using Minimax with Alpha-Beta pruning.
    
    Returns:
        Index (0-8) of the optimal move for AI
    """
    best_score = -math.inf
    move = None
    
    for i in range(9):
        if board[i] == EMPTY:
            board[i] = X
            score = minimax(board, False, -math.inf, math.inf)
            board[i] = EMPTY
            
            if score > best_score:
                best_score = score
                move = i
    
    return move

def human_move(board):
    while True:
        try:
            choice = int(input("Enter your move (1-9): "))
            if choice < 1 or choice > 9:
                print("Please enter a number from 1 to 9.")
                continue
            
            index = choice - 1
            
            if board[index] != EMPTY:
                print("That position is already occupied. Choose another.")
                continue
            
            board[index] = O
            break
        
        except ValueError:
            print("Invalid input. Enter a number from 1 to 9.")

def ai_move(board):
    move = best_ai_move(board)
    board[move] = X
    print(f"AI chooses position {move + 1}")

def play_game():
    board = [EMPTY] * 9
    
    print("Welcome to Tic-Tac-Toe")
    print("You are O, AI is X")
    print_reference_board()
    
    # AI goes first to match our earlier minimax examples
    current_player = O
    
    while True:
        print_board(board)
        
        winner = check_winner(board)
        if winner == X:
            print("AI wins.")
            break
        elif winner == O:
            print("You win.")
            break
        elif is_full(board):
            print("It's a draw.")
            break
        
        if current_player == O:
            human_move(board)
            current_player = X
        else:
            ai_move(board)
            current_player = O

if __name__ == "__main__":
    play_game()
