from deck import Deck
import random
from typing import Tuple

SMALL_BLIND = 5
BIG_BLIND = 10


def main() -> None:
    print("♠️ CASINO TEXAS HOLD'EM ♠️")
    try:
        name = input("Enter your name: ").strip() or "Player"
    except (EOFError, KeyboardInterrupt):
        print("\nNo name entered, using 'Player'.")
        name = "Player"

    player_balance = 500
    bot_balance = 500

    try:
        while player_balance > 0 and bot_balance > 0:
            print(f"\n{name}: ${player_balance} | Bot: ${bot_balance}")
            player_balance, bot_balance = play_round(
                name, player_balance, bot_balance
            )

            again = input("\nPlay another round? (y/n) ").lower()
            if again != "y":
                break
    except (EOFError, KeyboardInterrupt):
        print("\nGame interrupted.")

    print("\n💀 GAME OVER 💀")
    print(f"{name}: ${player_balance} | Bot: ${bot_balance}")


def player_action(player_balance: int, current_bet: int) -> Tuple[str, int]:
    while True:
        try:
            action = input("Choose action: (c)all/check, (r)aise, (f)old: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nInput interrupted, folding by default.")
            return "fold", 0

        if action == "f":
            return "fold", 0
        elif action == "c":
            call_amount = min(current_bet, player_balance)
            return "call", call_amount
        elif action == "r":
            try:
                raise_amount = int(input("Enter raise amount: "))
                if raise_amount <= 0:
                    print("Please enter a positive raise.")
                    continue
                if raise_amount > player_balance:
                    print("Not enough balance!")
                    continue
                return "raise", raise_amount
            except ValueError:
                print("Please enter a valid integer.")
                continue
        else:
            print("Unrecognized option.")
            continue


def bot_action(bot_balance: int, current_bet: int) -> Tuple[str, int]:
    if current_bet >= bot_balance:
        return "call", bot_balance

    choice = random.randint(1, 10)
    if choice <= 7:
        call_amount = min(current_bet, bot_balance)
        print("Bot calls")
        return "call", call_amount
    elif choice <= 9:
        raise_amount = min(20, bot_balance)
        print(f"Bot raises {raise_amount}")
        return "raise", raise_amount
    else:
        print("Bot folds!")
        return "fold", 0


def betting_round(name: str,
                  player_balance: int,
                  bot_balance: int,
                  pot: int,
                  current_bet: int) -> Tuple[int, int, int]:
    print(f"\nCurrent pot: ${pot}")
    print(f"Current bet to match: ${current_bet}")

    action, amount = player_action(player_balance, current_bet)
    if action == "fold":
        print("You folded. Bot wins the pot.")
        bot_balance += pot
        return player_balance, bot_balance, -1
    elif action == "call":
        player_balance -= amount
        pot += amount
    elif action == "raise":
        player_balance -= amount
        pot += amount
        current_bet = amount

    action, amount = bot_action(bot_balance, current_bet)
    if action == "fold":
        print("Bot folded. You win the pot!")
        player_balance += pot
        return player_balance, bot_balance, -1
    elif action == "call":
        bot_balance -= amount
        pot += amount
    elif action == "raise":
        bot_balance -= amount
        pot += amount
        current_bet = amount

    return player_balance, bot_balance, pot


def deal_flop(deck):
    deck.deal(3, deck.table_cards)
    print("\n--- FLOP ---")
    deck.show_cards(deck.table_cards)


def deal_turn(deck):
    deck.deal(1, deck.table_cards)
    print("\n--- TURN ---")
    deck.show_cards(deck.table_cards)


def deal_river(deck):
    deck.deal(1, deck.table_cards)
    print("\n--- RIVER ---")
    deck.show_cards(deck.table_cards)


def showdown(deck, player_balance, bot_balance, pot):
    print("\n=== SHOWDOWN ===")
    print("Bot cards:")
    deck.show_cards(deck.bot_cards)

    player_score = deck.get_hand_value(deck.player_cards + deck.table_cards)
    bot_score = deck.get_hand_value(deck.bot_cards + deck.table_cards)

    if player_score > bot_score:
        print("🏆 You win the pot!")
        player_balance += pot
    elif bot_score > player_score:
        print("🤖 Bot wins the pot!")
        bot_balance += pot
    else:
        print("Split pot!")
        player_balance += pot // 2
        bot_balance += pot // 2

    print(f"Pot was: ${pot}")
    return player_balance, bot_balance


def play_round(name, player_balance, bot_balance):
    deck = Deck()
    deck.shuffle()
    pot = 0

    player_balance -= SMALL_BLIND
    bot_balance -= BIG_BLIND
    pot += SMALL_BLIND + BIG_BLIND
    print(f"\nBlinds posted: {name} ${SMALL_BLIND}, Bot ${BIG_BLIND}")
    current_bet = BIG_BLIND

    deck.deal(2, deck.player_cards)
    deck.deal(2, deck.bot_cards)

    print("\nYour cards:")
    deck.show_cards(deck.player_cards)

    player_balance, bot_balance, pot = betting_round(
        name, player_balance, bot_balance, pot, current_bet
    )
    if pot == -1:
        return player_balance, bot_balance

    deal_flop(deck)
    player_balance, bot_balance, pot = betting_round(
        name, player_balance, bot_balance, pot, 0
    )
    if pot == -1:
        return player_balance, bot_balance

    deal_turn(deck)
    player_balance, bot_balance, pot = betting_round(
        name, player_balance, bot_balance, pot, 0
    )
    if pot == -1:
        return player_balance, bot_balance

    deal_river(deck)
    player_balance, bot_balance, pot = betting_round(
        name, player_balance, bot_balance, pot, 0
    )
    if pot == -1:
        return player_balance, bot_balance

    return showdown(deck, player_balance, bot_balance, pot)


if __name__ == "__main__":
    main()