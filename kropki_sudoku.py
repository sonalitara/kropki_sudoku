import sys

# Project Description: Implement the Backtracking Algorithm solve the Kropki Sudoku puzzle.
# -----------------------------------------------------------------------------------------------

def is_complete(game_board):
    for row in game_board:
        for cell in row:
            if cell == 0:
                return False
    return True

def enforce_horizontal_constraints(game_board, horizontal_dots, i, j):

    values = set(range(1, 10))

    # remove values that are eliminated by horizontal dot constraints
    if (j == 0):
        # left edge of game board
        if horizontal_dots[i][j] == 1:
            # white dot between current cell and right cell
            # if right cell has a value, then current cell's
            # values can only be 1 less or more than value in right cell
            neighbor = game_board[i][j+1]
            if (neighbor != 0):
                values = set([neighbor-1, neighbor+1])
        elif horizontal_dots[i][j] == 2:
            # black dot between current cell and right cell
            # if right cell has a value, then current cell's
            # values can only be half or double the value in right cell
            neighbor = game_board[i][j+1]
            if (neighbor != 0):
                if (neighbor % 2 == 0):
                    # even neighbor
                    if (neighbor * 2 <= 8):
                        values = set([neighbor//2, neighbor*2])
                    else:
                        values = set([neighbor//2])
                else:
                    # odd neighbor
                    if (neighbor * 2 <= 8):
                        values = set([neighbor*2])
                    else:
                        # neighbor is 5, 7, or 9, illegal with black dot
                        return set()
    elif (j == 8):
        # right edge of game board
        if horizontal_dots[i][j-1] == 1:
            # white dot between left cell and current cell
            neighbor = game_board[i][j-1]
            if (neighbor != 0):
                values = set([neighbor-1, neighbor+1])
        elif horizontal_dots[i][j-1] == 2:
            # black dot between left cell and current cell
            neighbor = game_board[i][j-1]
            if (neighbor != 0):
                if (neighbor % 2 == 0):
                    if (neighbor * 2 <= 8):
                        values = set([neighbor//2, neighbor*2])
                    else:
                        values = set([neighbor//2])
                else:
                    if (neighbor * 2 <= 8):
                        values = set([neighbor*2])
                    else:
                        return set()
    else:
        # middle cells
        # left cell
        if horizontal_dots[i][j-1] == 1:
            # white dot between left cell and current cell
            neighbor = game_board[i][j-1]
            if (neighbor != 0):
                values = set([neighbor-1, neighbor+1])
        elif horizontal_dots[i][j-1] == 2:
            # black dot between left cell and current cell
            neighbor = game_board[i][j-1]
            if (neighbor != 0):
                if (neighbor % 2 == 0):
                    if (neighbor * 2 <= 8):
                        values = set([neighbor//2, neighbor*2])
                    else:
                        values = set([neighbor//2])
                else:
                    if (neighbor * 2 <= 8):
                        values = set([neighbor*2])
                    else:
                        return set()
        
        # right cell
        if horizontal_dots[i][j] == 1:
            # white dot between current cell and right cell
            neighbor = game_board[i][j+1]
            if (neighbor != 0):
                values = values.intersection(set([neighbor-1, neighbor+1]))
        elif horizontal_dots[i][j] == 2:
            # black dot between current cell and right cell
            neighbor = game_board[i][j+1]
            if (neighbor != 0):
                if (neighbor % 2 == 0):
                    if (neighbor * 2 <= 8):
                        values = values.intersection(set([neighbor//2, neighbor*2]))
                    else:
                        values = values.intersection(set([neighbor//2]))
                else:
                    if (neighbor * 2 <= 8):
                        values = values.intersection(set([neighbor*2]))
                    else:
                        return set()
    
    return values

def enforce_vertical_constraints(game_board, vertical_dots, i, j, values):
    
    # remove values that are eliminated by vertical dot constraints
    if (i == 0):
        # top edge of game board
        if vertical_dots[i][j] == 1:
            # white dot between current cell and bottom cell
            # if bottom cell has a value, then current cell's
            # values can only be 1 less or more than value in bottom cell
            neighbor = game_board[i+1][j]
            if (neighbor != 0):
                values = values.intersection(set([neighbor-1, neighbor+1]))
        elif vertical_dots[i][j] == 2:
            # black dot between current cell and bottom cell
            # if bottom cell has a value, then current cell's
            # values can only be half or double the value in bottom cell
            neighbor = game_board[i+1][j]
            if (neighbor != 0):
                if (neighbor % 2 == 0):
                    # even neighbor
                    if (neighbor * 2 <= 8):
                        values = values.intersection(set([neighbor//2, neighbor*2]))
                    else:
                        values = values.intersection(set([neighbor//2]))
                else:
                    # odd neighbor
                    if (neighbor * 2 <= 8):
                        values = values.intersection(set([neighbor*2]))
                    else:
                        # neighbor is 5, 7, or 9, illegal with black dot
                        return set()
    elif (i == 8):
        # bottom edge of game board
        if vertical_dots[i-1][j] == 1:
            # white dot between top cell and current cell
            neighbor = game_board[i-1][j]
            if (neighbor != 0):
                values = values.intersection(set([neighbor-1, neighbor+1]))
        elif vertical_dots[i-1][j] == 2:
            # black dot between top cell and current cell
            neighbor = game_board[i-1][j]
            if (neighbor != 0):
                if (neighbor % 2 == 0):
                    if (neighbor * 2 <= 8):
                        values = values.intersection(set([neighbor//2, neighbor*2]))
                    else:
                        values = values.intersection(set([neighbor//2]))
                else:
                    if (neighbor * 2 <= 8):
                        values = values.intersection(set([neighbor*2]))
                    else:
                        return set()
    else:
        # middle cells
        # top cell
        if vertical_dots[i-1][j] == 1:
            # white dot between top cell and current cell
            neighbor = game_board[i-1][j]
            if (neighbor != 0):
                values = values.intersection(set([neighbor-1, neighbor+1]))
        elif vertical_dots[i-1][j] == 2:
            # black dot between top cell and current cell
            neighbor = game_board[i-1][j]
            if (neighbor != 0):
                if (neighbor % 2 == 0):
                    if (neighbor * 2 <= 8):
                        values = values.intersection(set([neighbor//2, neighbor*2]))
                    else:
                        values = values.intersection(set([neighbor//2]))
                else:
                    if (neighbor * 2 <= 8):
                        values = values.intersection(set([neighbor*2]))
                    else:
                        return set()
            
        # bottom cell
        if vertical_dots[i][j] == 1:
            # white dot between current cell and bottom cell
            neighbor = game_board[i+1][j]
            if (neighbor != 0):
                values = values.intersection(set([neighbor-1, neighbor+1]))
        elif vertical_dots[i][j] == 2:
            # black dot between current cell and bottom cell
            neighbor = game_board[i+1][j]
            if (neighbor != 0):
                if (neighbor % 2 == 0):
                    if (neighbor * 2 <= 8):
                        values = values.intersection(set([neighbor//2, neighbor*2]))
                    else:
                        values = values.intersection(set([neighbor//2]))
                else:
                    if (neighbor * 2 <= 8):
                        values = values.intersection(set([neighbor*2]))
                    else:
                        return set()
        
    return values

def remaining_values(game_board, horizontal_dots, vertical_dots, i, j):
    
    variable = {}
    variable['unassigned_neighbors'] = 0

    values = enforce_horizontal_constraints(game_board, horizontal_dots, i, j)
    values = enforce_vertical_constraints(game_board, vertical_dots, i, j, values)

    # remove values that are already in the same row or column
    for k in range(9):
        if game_board[i][k] in values:
            values.remove(game_board[i][k])
        if game_board[k][j] in values:
            values.remove(game_board[k][j])

        if ((k != j) and game_board[i][k] == 0):
            variable['unassigned_neighbors'] += 1
        
        if ((k != i) and game_board[k][j] == 0):
            variable['unassigned_neighbors'] += 1


    # remove values that are already in the same 3x3 block
    # define 3x3 block as one of the 9 3x3 blocks in the 9x9 game board
    block_i = i // 3 
    block_j = j // 3
    for k in range(3):
        for l in range(3):
            neighbor = game_board[block_i * 3 + k][block_j * 3 + l]
            if neighbor in values:
                values.remove(neighbor)
            if ((block_i * 3 + k != i) and (block_j * 3 + l != j) and neighbor == 0):
                variable['unassigned_neighbors'] += 1
    variable['i_j'] = (i, j)
    variable['values'] = values
    variable['num_remaining_values'] = len(values)
    return variable

def minimum_remaining_values(game_board, horizontal_dots, vertical_dots):
    variables = []
    min_values = 10
    for i in range(9):
        for j in range(9):
            if game_board[i][j] == 0:
                variable = remaining_values(game_board, horizontal_dots, vertical_dots, i, j)
                if variable['num_remaining_values'] < min_values:
                    variables = [variable]
                    min_values = variable['num_remaining_values']
                elif variable['num_remaining_values'] == min_values:
                    variables.append(variable)
                
    return variables

def select_unassigned_variable(game_board, horizontal_dots, vertical_dots):
    # minimum remaining value heuristic
    variables = minimum_remaining_values(game_board, horizontal_dots, vertical_dots)
    selected_variable = None

    # degree heuristic
    if len(variables) > 1:
        # degree heuristic- filter variables to find the one/s with the most unassigned neighbors
        max_unassigned_neighbors = -1
        for variable in variables:
            if variable['unassigned_neighbors'] > max_unassigned_neighbors:
                max_unassigned_neighbors = variable['unassigned_neighbors']
                selected_variable = variable
    elif len(variables) == 1:
        selected_variable = variables[0]
    else:
        return None    

    return selected_variable

def backtracking_search(game_board, horizontal_dots, vertical_dots):

    # if assignment is complete, then return assignment (game board)
    if is_complete(game_board):
        return game_board
    
    # var = SELECT-UNASSIGNED-VARIABLE(csp, assignment)
    variable = select_unassigned_variable(game_board, horizontal_dots, vertical_dots)
    if variable is None:
        print("No unassigned variables found. Error. Shouldn't get here bc of is_complete check.")
        return None
    
    i, j = variable['i_j']

    # for each consistent value in ORDER-DOMAIN-VALUES(csp, var, assignment) do
    for value in variable['values']:
        # add {var = value} to assignment
        game_board[i][j] = value
        # result = BACKTRACKING-SEARCH(csp, assignment)
        result = backtracking_search(game_board, horizontal_dots, vertical_dots)
        # if result is not failure then return result
        if result is not None:
            # success
            return result
        
        # failure
        # remove {var = value} from assignment
        game_board[i][j] = 0
    
    # return failure
    return None

# function for printing state of board game
def print_game_board(game_board):
    for row in game_board:
        print(" ".join(map(str, row)))
    print()

# main function: read in input arrays from files
def main(input_file_name, output_file_name):

    # read in input arrays from files
    input_file = open(input_file_name, "r")
    output_file = open(output_file_name, "w")

    # read in the initial cell values of the game board
    game_board = []
    for i in range(9):
        row = input_file.readline().split()
        game_board.append([int(cell) for cell in row])

    input_file.readline()  # Skip the blank line
    
    # read in the locations of dots between horizontally-adjacent cells
    horizontal_dots = []
    for i in range(9):
        row = input_file.readline().split()
        horizontal_dots.append([int(dot) for dot in row])
    
    input_file.readline()  # Skip the blank line

    # read in the locations of dots between vertically-adjacent cells
    vertical_dots = []
    for i in range(8):
        row = input_file.readline().split()
        vertical_dots.append([int(dot) for dot in row])

    # close the input file
    input_file.close()

    # solve the Kropki Sudoku puzzle
    game_board = backtracking_search(game_board, horizontal_dots, vertical_dots)

    if game_board:
        print("Solved game board:")
        print_game_board(game_board)
        for row in game_board:
            output_file.write(" ".join(map(str, row)) + "\n")
    else:
        output_file.write("No solution exists.\n")

    # close the output file
    output_file.close()

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 kropki_sudoku.py <input_file> <output_file>")
    else:
        main(sys.argv[1], sys.argv[2])