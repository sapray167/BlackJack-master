import random
from constants import * # from starts to give path

class Deck:
    def __init__(self):
        self.cards = []
        self.build()

    def build(self):
        self.cards = [] # Reset deck
        for value in RANKS:
            for suit in SUITS:
                self.cards.append((value, suit)) # tuples bcz immutable
  
    def shuffle(self):
        random.shuffle(self.cards)
        
    def deal(self):
        if len(self.cards) > 0:
            return self.cards.pop()
        else:
            self.build()
            self.shuffle() # Shuffle the new deck
            return self.cards.pop()
            
class Hand: 
    def __init__(self):
        self.cards = []  # why
        self.card_img = []
        self.value = 0 

    def add_card(self, card): # adds GUI to the cards
        self.cards.append(card)
        card_name = "".join((card[0], card[1]))
        self.card_img.append(card_name)
        self.calc_hand()

    def calc_hand(self):
        self.value = 0
        aces = 0
        for card in self.cards:
            rank = card[0]
            if rank in ['J', 'Q', 'K', '10']:
                self.value += 10
            elif rank == 'A':
                aces += 1
                self.value += 11 # Start by assuming Ace is 11
            else:
                self.value += int(rank)
        
        # If we bust then check if we can turn an 11-Ace into a 1-Ace
        while self.value > 21 and aces > 0:
            self.value -= 10
            aces -= 1

    def display_cards(self):
        # returns the list of strings like ['AC', '10H']
        return self.card_img