import random

board = [0 for _ in range(9)]
N = 0  # None symbol or no victory/draw status code
X = 1  # X symbol or X victory status code (X)
C = 2  # Circle symbol or circle victory status code (O)
D = 3  # Draw status code


def get_symbol(symbol: int) -> None:
    return ' ' if symbol == N else 'X' if symbol == X else 'O'


def set_symbol(symbol: int, line: int, col: int) -> bool:
    if not board[line*3 + col] == N:
        return False
    board[line*3 + col] = symbol
    return True


def show_board() -> None:
    print('    1   2   3\n  ', end='')
    print('----' * 3 + '-')
    for i in range(3):
        print(i + 1, end=' ')
        for j in range(3):
            print(f"| {get_symbol(board[i*3 + j])} ", end='')
        print('|\n  ', end='')
        print('----' * 3 + '-')


def verify_win() -> int:
    for i in range(3):
        if board[i*3 + 0] == board[i*3 + 1] == board[i*3 + 2]:
            return board[i*3 + 0]
        if board[i] == board[i + 3] == board[i + 6]:
            return board[i]
    if board[0] == board[4] == board[8] or board[2] == board[4] == board[6]:
        return board[4]

    total_non_blank_squares = 0
    for i in range(9):
        if board[i] != N:
            total_non_blank_squares += 1
    if total_non_blank_squares == 9:
        return D

    return N


def random_play(symbol: int) -> None:
    while True:
        random_pos = random.randint(0, 8)
        if set_symbol(symbol, random_pos // 3, random_pos % 3):
            break


def main() -> None:
    player_symbol = C
    computer_symbol = X
    while True:
        if verify_win():
            break

        set_symbol(computer_symbol, 1, 1)

        while True:
            show_board()
            current_status = verify_win()
            if current_status == D:
                print("Draw game!")
                exit(0)
            if current_status == X or current_status == C:
                print(f"Victory for {get_symbol(current_status)}!")
                exit(0)

            print("Enter <line> <column>")
            user_input = input().split()
            line, column = int(user_input[0]) - 1, int(user_input[1]) - 1

            if line not in range(3) and column not in range(3):
                print("Invalid input")
                continue

            if not set_symbol(player_symbol, line, column):
                print("Square already assigned")
                continue

            show_board()

            current_status = verify_win()
            if current_status == X or current_status == C:
                print(f"Victory for {get_symbol(current_status)}!")
                exit(0)
            if current_status == D:
                print("Draw game!\n")
                exit(0)

            print("Computer's turn")
            random_play(computer_symbol)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        exit(0)
