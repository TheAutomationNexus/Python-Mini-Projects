# Display game title banner
print("_-"*6)
print("Tic Tac Toe")
print("-_"*6,"\n")

# Initialize 1D board list representing slots 1-9 (indexes 0-8)
board=["1","2","3","4","5","6","7","8","9"]


def print_board(board):
    print(f"\n {board[0]}| {board[1]}| {board[2]}")
    print("--+--+--")
    print(f" {board[3]}| {board[4]}| {board[5]}")
    print("--+--+--")
    print(f" {board[6]}| {board[7]}| {board[8]}")

    
def check_winner(board,Current_player):
    win_combs=[
        [0,3,6],[1,4,7],[2,5,8], #Vertical Columns
        [0,1,2],[3,4,5],[6,7,8], #Horizontal Rows
        [0,4,8],[2,4,6]          #Diagonals
        ]
    for combo in win_combs:
        if board[combo[0]]==Current_player and board[combo[1]]==Current_player and board[combo[2]]==Current_player :
            return True
    return False


Current_player="X"
turns=0     # Track total valid moves to detect a draw at 9 turns

# Main game loop
while True:
    print_board(board)
    
    # Validate numeric input and convert 1-9 slot choice to 0-8 list index
    try:
        move=int(input(f"\nPlayer {Current_player},choose a slot (1-9):\n"))-1
        if move<0 or move>8:
            print("Enter only between 1 to 9")
            continue
    except ValueError:
        print("Enter only number between 1 to 9")
        continue
    else:
        # Prevent overwriting an already claimed slot
        if board[move] in ["X","O"]:
            print("Slot already taken.Try Again.")
            continue
        else:
            # Record move and check for win or draw conditions
            board[move]=Current_player
            turns+=1
            if check_winner(board,Current_player):
                print_board(board)
                print(f"\nPlayer {Current_player} wins!")
                break
            
            if turns==9:
                print_board(board)
                print("\nIt's a draw.")
                break

            
            # Switch active player for the next turn
            if Current_player=="X":
                Current_player="O"
            else:
                Current_player="X"
                
