from card import Card
from strategy import MatchStrategy
import random

class MemoryGameLogic:
    def __init__(self, rows, cols, match_strategy: MatchStrategy):
        self.rows = rows
        self.cols = cols
        self.match_strategy = match_strategy
        self.cards = []
        self.flipped_cards = []
        self.tries = 0
        self.matched_count = 0
        self.reset_game()

    def reset_game(self):
        total = self.rows * self.cols
        values = list(range(1, total // 2 + 1)) * 2
        random.shuffle(values)
        self.cards = [[Card(values[i * self.cols + j]) for j in range(self.cols)] for i in range(self.rows)]
        self.flipped_cards = []
        self.tries = 0
        self.matched_count = 0

    def flip_card(self, row, col):
        card = self.cards[row][col]
        if card.flipped or card.matched:
            return False
        card.flip()
        self.flipped_cards.append(card)
        return True

    def check_match(self):
        if len(self.flipped_cards) != 2:
            return False
        self.tries += 1
        if self.match_strategy.is_match(self.flipped_cards):
            for card in self.flipped_cards:
                card.match()
            self.matched_count += 2
            self.flipped_cards = []
            return True
        else:
            for card in self.flipped_cards:
                card.flip()
            self.flipped_cards = []
            return False

    def is_finished(self):
        return self.matched_count == self.rows * self.cols 