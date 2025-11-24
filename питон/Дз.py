import random
import os

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

def board_size():
    while True:
        try:
            size = int(input("Введите размер поля (3-9): "))
            if 3 <= size <= 9:
                return size
            else:
                print("Неправильный размер поля, попробуйте снова")
        except ValueError:
            print("Пожалуйста, введите число")

def create_board(size):
    return [['.' for _ in range(size)] for _ in range(size)]

def draw_board(board, size):
    print(" ", end=" ")
    for col in range(1, size + 1):
        print(col, end=" ")
    print()
    
    for i in range(size):
        print(i + 1, end=" ")
        for j in range(size):
            print(board[i][j], end=" ")
        print()

def take_input(board, size, token):
    valid = False
    while not valid:
        try:
            answer = input(f"Ход {token}. Введите строку и столбец (например, 1 2): ")
            row, col = map(int, answer.split())
            if 1 <= row <= size and 1 <= col <= size:
                if board[row-1][col-1] == '.':
                    board[row-1][col-1] = token
                    valid = True
                else:
                    print("Эта клетка уже занята")
            else:
                print(f"Пожалуйста, введите числа от 1 до {size}!")
        except (ValueError, IndexError):
            print("Неправильный ввод. Пожалуйста, введите два числа через пробел (например: '1 2')")

def gen_win_comb(size):
    wins = []
    for i in range(size):
        wins.append([(i, j) for j in range(size)])
    for j in range(size):
        wins.append([(i, j) for i in range(size)])
    wins.append([(i, i) for i in range(size)])
    wins.append([(i, size-1-i) for i in range(size)])
    return wins

def check_win(board, win_comb):
    for combo in win_comb:
        first_row, first_col = combo[0]
        first = board[first_row][first_col]
        if first != '.':
            if all(board[i][j] == first for i, j in combo):
                return first
    return False

def main(board, size, win_comb, first_player):
    counter = 0
    total_cells = size * size
    current_player = first_player
    
    while True:
        draw_board(board, size)
        
        take_input(board, size, current_player)
        counter += 1

        winner = check_win(board, win_comb)
        if winner:
            draw_board(board, size)
            print(f"{winner} выиграл!")
            score_path = os.path.join(DATA_DIR, "Score.txt")
            with open(score_path, 'a', encoding='utf-8') as f:
                f.write(f"Победа: {winner}\n")
            return

        if counter == total_cells:
            draw_board(board, size)
            print("Ничья!")
            score_path = os.path.join(DATA_DIR, "Score.txt")
            with open(score_path, 'a', encoding='utf-8') as f:
                f.write("Ничья\n")
            return
        
        current_player = "O" if current_player == "X" else "X"

print("=" * 30)
print("КРЕСТИКИ-НОЛИКИ")
print("=" * 30)

while True:
    size = board_size()
    board = create_board(size)
    win_comb = gen_win_comb(size)
    first_player = random.choice(["X", "O"])
    print(f"\nИгра началась! Первый ход: {first_player}\n")
    main(board, size, win_comb, first_player)
    
    print("\nХотите сыграть еще раз? (Да/Нет)")
    answer = input().strip().lower()
    if answer not in ("да", "д", "yes", "y"):
        print("Спасибо за игру! До свидания!")
        break