def solve_sudoku(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    empty = []

    def get_box_index(r, c):
        return (r // 3) * 3 + (c // 3)

    # Initialize sets and list of empty cells
    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val == '.':
                empty.append((r, c))
            else:
                rows[r].add(val)
                cols[c].add(val)
                boxes[get_box_index(r, c)].add(val)

    def backtrack(idx):
        if idx == len(empty):
            return True

        r, c = empty[idx]
        box = get_box_index(r, c)
        for num in map(str, range(1, 10)):
            if num not in rows[r] and num not in cols[c] and num not in boxes[box]:
                board[r][c] = num
                rows[r].add(num)
                cols[c].add(num)
                boxes[box].add(num)

                if backtrack(idx + 1):
                    return True

                # backtrack
                board[r][c] = '.'
                rows[r].remove(num)
                cols[c].remove(num)
                boxes[box].remove(num)

        return False

    backtrack(0)


sudoku_board = [
    ["5","3",".",".","7",".",".",".","."],
    ["6",".",".","1","9","5",".",".","."],
    [".","9","8",".",".",".",".","6","."],
    ["8",".",".",".","6",".",".",".","3"],
    ["4",".",".","8",".","3",".",".","1"],
    ["7",".",".",".","2",".",".",".","6"],
    [".","6",".",".",".",".","2","8","."],
    [".",".",".","4","1","9",".",".","5"],
    [".",".",".",".","8",".",".","7","9"]
]

solve_sudoku(sudoku_board)

for row in sudoku_board:
    print(row)
