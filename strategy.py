from abc import ABC, abstractmethod
from typing import List
from card import Card

class MatchStrategy(ABC):
    @abstractmethod
    def is_match(self, cards: List[Card]) -> bool:
        pass

class SimpleMatchStrategy(MatchStrategy):
    def is_match(self, cards: List[Card]) -> bool:
        if len(cards) != 2:
            return False
        return cards[0].value == cards[1].value 