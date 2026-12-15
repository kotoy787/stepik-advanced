from random import choice as rand_choice, randint


def ask_for_game():
    greetings = [
        "Здравствуйте! Не желаете ли сыграть?",
        "Доброго времени суток! Хотите поиграть?",
        "Привет! Как насчет игры?",
    ]
    return rand_choice(greetings)


def show_field(field):
    emojis = {0: "⬜", 1: "❌", 2: "⭕"}
    for row in field:
        print("".join(emojis[cell] for cell in row))


def get_user_move(field, row, col, player_symbol):
    if field[row][col] == 0:
        field[row][col] = player_symbol
        return True
    return False


def get_computer_move(field, computer_symbol, player_symbol):
    # 1. Попробовать выиграть
    move = find_winning_move(field, computer_symbol)
    if move:
        row, col = move
        field[row][col] = computer_symbol
        return

    # 2. Заблокировать игрока
    move = find_winning_move(field, player_symbol)
    if move:
        row, col = move
        field[row][col] = computer_symbol
        return

    # 3. Случайный ход
    while True:
        pc_row = randint(0, 2)
        pc_col = randint(0, 2)
        if field[pc_row][pc_col] == 0:
            field[pc_row][pc_col] = computer_symbol
            break


def find_winning_move(field, symbol):
    # Строки
    for i in range(3):
        if field[i][0] == symbol and field[i][1] == symbol and field[i][2] == 0:
            return i, 2
        if field[i][0] == symbol and field[i][2] == symbol and field[i][1] == 0:
            return i, 1
        if field[i][1] == symbol and field[i][2] == symbol and field[i][0] == 0:
            return i, 0

    # Столбцы
    for j in range(3):
        if field[0][j] == symbol and field[1][j] == symbol and field[2][j] == 0:
            return 2, j
        if field[0][j] == symbol and field[2][j] == symbol and field[1][j] == 0:
            return 1, j
        if field[1][j] == symbol and field[2][j] == symbol and field[0][j] == 0:
            return 0, j

    # Диагонали
    if field[0][0] == symbol and field[1][1] == symbol and field[2][2] == 0:
        return 2, 2
    if field[0][0] == symbol and field[2][2] == symbol and field[1][1] == 0:
        return 1, 1
    if field[1][1] == symbol and field[2][2] == symbol and field[0][0] == 0:
        return 0, 0
    if field[0][2] == symbol and field[1][1] == symbol and field[2][0] == 0:
        return 2, 0
    if field[0][2] == symbol and field[2][0] == symbol and field[1][1] == 0:
        return 1, 1
    if field[1][1] == symbol and field[2][0] == symbol and field[0][2] == 0:
        return 0, 2

    return None


def check_win(field, symbol):
    # Строки
    for i in range(3):
        if field[i][0] == field[i][1] == field[i][2] == symbol:
            return True

    # Столбцы
    for j in range(3):
        if field[0][j] == field[1][j] == field[2][j] == symbol:
            return True

    # Диагонали
    if field[0][0] == field[1][1] == field[2][2] == symbol:
        return True
    if field[0][2] == field[1][1] == field[2][0] == symbol:
        return True

    return False


def is_draw(field):
    for row in field:
        if 0 in row:
            return False
    return True


def say_goodbye():
    farewells = ["До встречи!", "Пока!", "Спасибо за игру!"]
    print(rand_choice(farewells))


print(ask_for_game())
side = input("Чем играете? (1 - ❌, 2 - ⭕): ").strip()
if side == "2":
    player_symbol = 2
    computer_symbol = 1
    turn = "computer"
else:
    player_symbol = 1
    computer_symbol = 2
    turn = "player"

while True:  # цикл игры (сыграть еще?)
    field = [[0, 0, 0] for _ in range(3)]
    current_turn = turn

    # Внутренний цикл ходов (пока игра не закончится)
    while True:
        if current_turn == "player":
            while True:
                show_field(field)
                move = input("Ваш ход (ряд столбец): ").split()

                if len(move) == 2 and move[0].isdigit() and move[1].isdigit():
                    row = int(move[0])
                    col = int(move[1])

                    if 1 <= row <= 3 and 1 <= col <= 3:
                        row -= 1
                        col -= 1
                        if get_user_move(field, row, col, player_symbol):
                            break
                        else:
                            print("Клетка занята.")
                    else:
                        print("Введите числа от 1 до 3.")
                else:
                    print("Введите два числа через пробел.")

            if check_win(field, player_symbol):
                show_field(field)
                print("Вы победили!")
                break
            if is_draw(field):
                show_field(field)
                print("Ничья!")
                break

            current_turn = "computer"
        else:
            get_computer_move(field, computer_symbol, player_symbol)

            if check_win(field, computer_symbol):
                show_field(field)
                print("Компьютер победил!")
                break
            if is_draw(field):
                show_field(field)
                print("Ничья!")
                break

            current_turn = "player"

    again = input("Сыграем еще? (д/н): ").strip().lower()
    if again not in ("д", "да", "давай", "y", "yes"):
        say_goodbye()
        break