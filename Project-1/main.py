#implementation of 1 player tic tac toe game (You are O, Computer is X)
'''We Will Make Board using dictionary in which keys will be the location i.e 7,8,9... and values will be X or O or empty space and we will fill after player makes a move'''

theBoard = {'7': ' ' , '8': ' ' , '9': ' ' ,
            '4': ' ' , '5': ' ' , '6': ' ' ,
            '1': ' ' , '2': ' ' , '3': ' ' }

board_Keys = []
for key in theBoard:
    board_Keys.append(key)

''' We will have to print the updated board after every move in the game and
thus we will make a function in which we'll define the printBoard function
so that we can easily print the board everytime by calling this function. '''

def printBoard(board):
    print(board['7'] + '|' + board['8'] + '|' + board['9'])
    print('-+-+-')
    print(board['4'] + '|' + board['5'] + '|' + board['6'])
    print('-+-+-')
    print(board['1'] + '|' + board['2'] + '|' + board['3'])

# --- New Computer Logic ---
def computerMove(board):
    '''A simple computer player that finds the first available spot to place an 'X'.'''
    for key in board_Keys:
        # Check if the spot is empty
        if board[key] == ' ':
            board[key] = 'X'
            return True # Move made successfully
    return False # Should only happen if the board is full

# --- Main Game Logic ---
def game():
    # Only you play 'O', the computer plays 'X'
    turn = 'O' 
    count = 0
    gameOver = False

    for i in range(10):
        printBoard(theBoard)
        
        # Check for game over *before* a new move is made in the loop
        if gameOver:
            break

        # Player's Turn (O)
        if turn == 'O':
            print("It's your turn " + turn + ". Move to which place?")
            
            while True:
                move = input()
                if move in theBoard and theBoard[move] == ' ':
                    theBoard[move] = turn
                    count += 1
                    break
                elif move in theBoard and theBoard[move] != ' ':
                    print("That place is already filled. Try a different spot.")
                else:
                    print("Invalid input. Please enter a number from 1 to 9.")
            
        # Computer's Turn (X)
        elif turn == 'X':
            print("Computer is thinking...")
            computerMove(theBoard) # The computer makes its move
            count += 1
        
        # --- Win/Tie Check ---
        if count >= 5:
            if (theBoard['7'] == theBoard['8'] == theBoard['9'] != ' ' or
                theBoard['4'] == theBoard['5'] == theBoard['6'] != ' ' or
                theBoard['1'] == theBoard['2'] == theBoard['3'] != ' ' or
                theBoard['7'] == theBoard['4'] == theBoard['1'] != ' ' or
                theBoard['8'] == theBoard['5'] == theBoard['2'] != ' ' or
                theBoard['9'] == theBoard['6'] == theBoard['3'] != ' ' or
                theBoard['7'] == theBoard['5'] == theBoard['3'] != ' ' or
                theBoard['9'] == theBoard['5'] == theBoard['1'] != ' '):
                
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** " +turn + " won! ****")
                gameOver = True
                break
        
        if count == 9 and not gameOver:
            printBoard(theBoard)
            print("\nGame Over.\n")
            print("It's a Tie!!")
            gameOver = True
            break
            
        # Change player after every valid move (if game is not over)
        if turn == 'X':
            turn = 'O'
        else:
            turn = 'X'
    
if __name__ == "__main__":
    game()
    
    while True:
        restart = input("Do you want to play Again?(y/n): ")
        if restart.lower() == "y":
            # Reset the board
            for key in theBoard:
                theBoard[key] = " "
            game() 
        elif restart.lower() == "n":
            print("Thanks for playing!")
            break
        else:
            print("Please enter 'y' or 'n'.")