import random
from typing import List, Tuple

from card import Card


class Deck:

    def __init__(self):
        self.cards = []
        self.player_cards = []
        self.bot_cards = []
        self.table_cards = []

        ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10",
                 "Jack", "Queen", "King", "Ace"]
        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]

        for suit in suits:
            for rank in ranks:
                self.cards.append(Card(rank, suit))

    def shuffle(self):
        random.shuffle(self.cards)

    def deal(self, amount: int, where: list) -> None:
        if amount > len(self.cards):
            raise ValueError(f"Not enough cards in deck to deal {amount}")

        for _ in range(amount):
            where.append(self.cards.pop())

    def show_cards(self, cards: list) -> None:
        for card in cards:
            print(card)

    def get_values_and_suits(self, cards: List[Card]) -> Tuple[List[int], List[str]]:
        values_dict = {
            "2": 2, "3": 3, "4": 4, "5": 5, "6": 6,
            "7": 7, "8": 8, "9": 9, "10": 10,
            "Jack": 11, "Queen": 12, "King": 13, "Ace": 14
        }

        values: List[int] = []
        suits: List[str] = []

        for card in cards:
            values.append(values_dict[card.rank])
            suits.append(card.suit)

        values.sort()
        return values, suits

    def is_pair(self, values: List[int]) -> bool:
        for v in values:
            if values.count(v) == 2:
                return True
        return False

    def is_two_pair(self, values: List[int]) -> bool:
        pairs = 0
        checked: List[int] = []
        for v in values:
            if values.count(v) == 2 and v not in checked:
                pairs += 1
                checked.append(v)
        return pairs >= 2

    def is_three_of_a_kind(self, values: List[int]) -> bool:
        for v in values:
            if values.count(v) == 3:
                return True
        return False

    def is_four_of_a_kind(self, values: List[int]) -> bool:
        for v in values:
            if values.count(v) == 4:
                return True
        return False

    def is_flush(self, suits: List[str]) -> bool:
        for s in suits:
            if suits.count(s) >= 5:
                return True
        return False

    def is_straight(self, values: List[int]) -> bool:
        unique = list(set(values))
        unique.sort()
        for i in range(len(unique) - 4):
            if unique[i+4] - unique[i] == 4:
                return True
        if set([14, 2, 3, 4, 5]).issubset(set(values)):
            return True
        return False

    def is_full_house(self, values: List[int]) -> bool:
        has_three = False
        has_pair = False
        for v in values:
            if values.count(v) == 3:
                has_three = True
            if values.count(v) == 2:
                has_pair = True
        return has_three and has_pair

    def is_straight_flush(self, values: List[int], suits: List[str], cards: List[Card]) -> bool:
        return self.is_straight(values) and self.is_flush(suits)

    def get_hand_value(self, cards: List[Card]) -> int:
        values, suits = self.get_values_and_suits(cards)
        if self.is_straight_flush(values, suits, cards):
            return 8
        if self.is_four_of_a_kind(values):
            return 7
        if self.is_full_house(values):
            return 6
        if self.is_flush(suits):
            return 5
        if self.is_straight(values):
            return 4
        if self.is_three_of_a_kind(values):
            return 3
        if self.is_two_pair(values):
            return 2
        if self.is_pair(values):
            return 1
        return 0