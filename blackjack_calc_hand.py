from blackjack_deck import *

deck = Deck()
deck.shuffle()

player = Hand()
dealer = Hand()

for i in range(2): # for adding 2 cards at begining to each
    player.add_card(deck.deal())
    dealer.add_card(deck.deal())

print(player.cards)
print(dealer.cards)


player.add_card(deck.deal())

print(player.cards)

player.calc_hand()
dealer.calc_hand()

# for checking values
'''
print(player.value)
print(dealer.value)
'''