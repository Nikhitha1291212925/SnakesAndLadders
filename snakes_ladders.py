import random

ladders = {
    4: 14,
    9: 31,
    20: 38,
    28: 84,
    40: 59,
    51: 67,
    63: 81,
    71: 91
}

snakes = {
    17: 7,
    54: 34,
    62: 19,
    64: 60,
    87: 24,
    93: 73,
    95: 75,
    98: 79
}


def roll_dice():
    return random.randint(1, 6)


def check_snake_ladder(position):
    if position in ladders:
        print("  🪜 Wow! You climbed a ladder!")
        position = ladders[position]
    elif position in snakes:
        print("  🐍 Oh no! A snake pulled you down!")
        position = snakes[position]
    return position


def move_player(position, player, marker):
    dice = roll_dice()
    print(f"\n{marker} {player} rolled a {dice} 🎲")

    if position == 0:
        if dice == 6:
            position = 1
            print("  ✅ Entered the game!")
        else:
            print("  ⏳ Roll a 6 to enter the game.")
    else:
        if position + dice <= 100:
            position = check_snake_ladder(position + dice)
        else:
            print("  🎯 You need an exact roll to reach 100.")

    print(f"  📍 {player} position: {position}")
    return position


def print_board(player1, player2):
    # ANSI colors: P1 is red, P2 is cyan
    red = "\033[91m"
    cyan = "\033[96m"
    reset = "\033[0m"

    print("\n" + "=" * 55)
    print("SNAKES AND LADDERS".center(55))
    print("=" * 55)

    for row in range(9, -1, -1):
        numbers = list(range(row * 10 + 1, row * 10 + 11))

        # Zigzag the numbers: odd rows run right-to-left
        if row % 2 == 1:
            numbers.reverse()

        line = ""

        for number in numbers:
            occupants = []

            if player1 == number:
                occupants.append(red + "P1" + reset)
            if player2 == number:
                occupants.append(cyan + "P2" + reset)

            if occupants:
                cell = "|" + "/".join(occupants)
            elif number in ladders:
                cell = "|🪜 "
            elif number in snakes:
                cell = "|🐍 "
            else:
                cell = "|  "

            line += cell + f"{number:>3}"

        print(line + "|")

    print("=" * 55)
    print("P1 = Player 1  |  P2 = Player 2  |  🪜 Ladder  |  🐍 Snake")


def play_game():
    player1 = 0
    player2 = 0

    print("\n" + "=" * 55)
    print("WELCOME TO SNAKES AND LADDERS!".center(55))
    print("=" * 55)
    print("Press Enter to roll. The first player to reach 100 wins!")

    while player1 < 100 and player2 < 100:
        print_board(player1, player2)

        input("\nPlayer 1: Press Enter to roll...")
        player1 = move_player(player1, "Player 1", "P1")

        if player1 == 100:
            print("\n🏆 PLAYER 1 WINS THE GAME! 🏆")
            print_board(player1, player2)
            break

        input("\nPlayer 2: Press Enter to roll...")
        player2 = move_player(player2, "Player 2", "P2")

        if player2 == 100:
            print("\n🏆 PLAYER 2 WINS THE GAME! 🏆")
            print_board(player1, player2)
            break

    print("\n" + "=" * 55)
    print("GAME OVER!".center(55))
    print("=" * 55)


play_game()