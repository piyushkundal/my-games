"""
Simple terminal Tic-Tac-Toe: You (X) vs Computer (O).
Run: python3 app.py
"""

import random

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # cols
    (0, 4, 8), (2, 4, 6),             # diagonals
]


def print_board(board):
    print()
    for r in range(3):
        row = board[r * 3:r * 3 + 3]
        print(" " + " | ".join(cell if cell != " " else str(i + r * 3 + 1) for i, cell in enumerate(row)))
        if r < 2:
            print("---+---+---")
    print()


def winner(board):
    for a, b, c in WIN_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    if " " not in board:
        return "draw"
    return None


def empty_cells(board):
    return [i for i, v in enumerate(board) if v == " "]


def computer_move(board):
    # 1. Win if possible
    for i in empty_cells(board):
        test = board[:]
        test[i] = "O"
        if winner(test) == "O":
            return i
    # 2. Block player's win
    for i in empty_cells(board):
        test = board[:]
        test[i] = "X"
        if winner(test) == "X":
            return i
    # 3. Take center
    if board[4] == " ":
        return 4
    # 4. Take a corner
    corners = [i for i in (0, 2, 6, 8) if board[i] == " "]
    if corners:
        return random.choice(corners)
    # 5. Anything left
    return random.choice(empty_cells(board))


def player_move(board):
    while True:
        raw = input("Your move (1-9): ").strip()
        if not raw.isdigit() or not (1 <= int(raw) <= 9):
            print("Enter a number from 1 to 9.")
            continue
        idx = int(raw) - 1
        if board[idx] != " ":
            print("That cell is taken. Pick another.")
            continue
        return idx


def main():
    print("=== Tic-Tac-Toe: You (X) vs Computer (O) ===")
    board = [" "] * 9
    print_board(board)

    turn = "X"  # player starts
    while True:
        if turn == "X":
            idx = player_move(board)
            board[idx] = "X"
        else:
            idx = computer_move(board)
            board[idx] = "O"
            print(f"Computer plays {idx + 1}.")

        print_board(board)
        result = winner(board)
        if result == "X":
            print("You win! 🎉")
            break
        elif result == "O":
            print("Computer wins.")
            break
        elif result == "draw":
            print("It's a draw.")
            break

        turn = "O" if turn == "X" else "X"

    again = input("Play again? (y/n): ").strip().lower()
    if again == "y":
        main()
    else:
        print("Thanks for playing.")


if __name__ == "__main__":
    main()
