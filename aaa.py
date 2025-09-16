def print_field(field):
    """Печатает игровое поле."""
    print("    0   1   2")
    for i in range(3):
        row = f"{i}  {field[i][0]} | {field[i][1]} | {field[i][2]}"
        print(row)
        if i < 2:
            print("  ------------")

def check_win(field, player):
    """Проверяет, выиграл ли игрок."""
    for i in range(3):
        if all(field[i][j] == player for j in range(3)):  # строка
            return True
        if all(field[j][i] == player for j in range(3)):  # столбец
            return True
    if all(field[i][i] == player for i in range(3)):      # диагональ \
        return True
    if all(field[i][2 - i] == player for i in range(3)):  # диагональ /
        return True
    return False

def is_valid_move(x, y, field):
    """Проверка, что ход в пределах поля и клетка свободна."""
    if 0 <= x < 3 and 0 <= y < 3:
        if field[x][y] == " ":
            return True
        else:
            print("Клетка уже занята!")
    else:
        print("❗ Координаты вне допустимого диапазона (0-2).")
    return False

def play():
    """Основная функция игры."""
    field = [[" " for _ in range(3)] for _ in range(3)]
    move_count = 0

    print("Игра Крестики-Нолики")
    print_field(field)

    while move_count < 9:
        current_player = "X" if move_count % 2 == 0 else "O"
        print(f"\nХод игрока {current_player}")

        # Получаем координаты
        try:
            coords = input("Введите координаты (x y): ").split()
            if len(coords) != 2:
                print("❗ Введите две координаты через пробел.")
                continue
            x, y = map(int, coords)
        except ValueError:
            print("❗ Введите числовые координаты.")
            continue

        # Проверка хода
        if not is_valid_move(x, y, field):
            continue

        # Выполняем ход
        field[x][y] = current_player
        move_count += 1
        print_field(field)

        # Проверка победы
        if check_win(field, current_player):
            print(f"🎉 Игрок {current_player} победил!")
            break
    else:
        print("Ничья!")

# Запуск игры
play()