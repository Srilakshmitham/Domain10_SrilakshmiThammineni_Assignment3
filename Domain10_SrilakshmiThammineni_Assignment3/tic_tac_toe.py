import math

# Initialize board
board = [" " for _ in range(9)]

def print_board(board):
    for i in range(3):
        print("|".join(board[i*3:(i+1)*3]))
        if i < 2:
            print("-----")

def check_winner(board, player):
    win_positions = [
        [0,1,2],[3,4,5],[6,7,8],  
            [0,3,6],[1,4,7],[2,5,8],  
               [0,4,8],[2,4,6]           
        
    ]
    for pos in win_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]] == player:
            return True
    return False

def check_draw(board):
    return " " not in board

# Minimax algorithm
def minimax(board, depth, is_ai):
    if check_winner(board, "O"):
        return 1
    if check_winner(board, "X"):
        return -1
    if check_draw(board):
        return 0

    if is_ai:
        max_eval = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                eval = minimax(board, depth+1, False)
                board[i] = " "
                max_eval = max(max_eval, eval)
        return max_eval
    else:
        min_eval = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                eval = minimax(board, depth+1, True)
                board[i] = " "
                min_eval = min(min_eval, eval)
        return min_eval

# AI move
def ai_move(board):
    best_score = -math.inf
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    board[move] = "O"

# Player move
def player_move(board):
    while True:
        try:
            move = int(input("Enter your move (1-9): ")) - 1
            if 0 <= move <= 8 and board[move] == " ":
                board[move] = "X"
                break
            else:
                print("Invalid move! Try again.")
        except:
            print("Enter a valid number.")

# Main game loop
def play_game():
    print("Tic-Tac-Toe! You are X, AI is O")
    print_board(board)
    while True:
        player_move(board)
        print_board(board)
        if check_winner(board, "X"):
            print("You win!")
            break
        if check_draw(board):
            print("Draw!")
            break
        ai_move(board)
        print("AI moved:")
        print_board(board)
        if check_winner(board, "O"):
            print("AI wins!")
            break
        if check_draw(board):
            print("Draw!")
            break

# Start game
if __name__ == "__main__":
    play_game()
