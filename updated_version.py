import pygame
from blackjack_deck import *
from constants import *
import sys
import time
pygame.init() # initializes all modules of pygame

clock = pygame.time.Clock()

gameDisplay = pygame.display.set_mode((display_width, display_height))

pygame.display.set_caption('BlackJack')
gameDisplay.fill(background_color)
pygame.draw.rect(gameDisplay, grey, pygame.Rect(0, 0, 250, 700)) # drawing the rectangle on the left side

###text object render
def text_objects(text, font):
    textSurface = font.render(text, True, black)
    return textSurface, textSurface.get_rect()

def end_text_objects(text, font, color):
    textSurface = font.render(text, True, color)
    return textSurface, textSurface.get_rect()


#game text display
def game_texts(text, x, y):
    TextSurf, TextRect = text_objects(text, textfont)
    TextRect.center = (x, y)
    gameDisplay.blit(TextSurf, TextRect)

    pygame.display.update()

 
def game_finish(text, x, y, color):
    TextSurf, TextRect = end_text_objects(text, game_end, color)
    TextRect.center = (x, y)
    gameDisplay.blit(TextSurf, TextRect)
    pygame.display.update()

def black_jack(text, x, y, color):
    TextSurf, TextRect = end_text_objects(text, blackjack, color)
    TextRect.center = (x, y)
    gameDisplay.blit(TextSurf, TextRect)
    pygame.display.update()
    
#button display
def button(msg, x, y, w, h, ic, ac, action=None):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    if x + w > mouse[0] > x and y + h > mouse[1] > y:
        pygame.draw.rect(gameDisplay, ac, (x, y, w, h))
        if click[0] == 1 and action is not None:
            action()
    else:
        pygame.draw.rect(gameDisplay, ic, (x, y, w, h))

    TextSurf, TextRect = text_objects(msg, font)
    TextRect.center = (x + w/2, y + h/2)
    gameDisplay.blit(TextSurf, TextRect) # gamedisplay is the entire screen, TextSurf is the surface where the text is written and text rect is the rectangle 
    # blit is for drawing the one surface onto another surface


class Play:
    def __init__(self):
        self.deck = Deck()
        self.dealer = Hand()
        self.player = Hand()
        self.deck.shuffle()
        self.in_game = False

        self.bankroll = 1000
        self.bet = 0

    def place_bet(self, amount):
        if amount <= self.bankroll:
            self.bet = amount

            game_texts(f"Bet placed: {amount}", 500, 50)
            game_texts(f'Bankroll: {self.bankroll}', 500, 90)
        else:
            game_texts("Not enough funds!", 500, 120)

        pygame.draw.rect(gameDisplay, background_color, pygame.Rect(650, 30, 500, 100))
        
    def blackjack(self):

        self.dealer.calc_hand()
        self.player.calc_hand()

        show_dealer_card = pygame.image.load('img/' + self.dealer.card_img[1] + '.png').convert()
        
        if self.player.value == 21 and self.dealer.value == 21:
            gameDisplay.blit(show_dealer_card, (510, 200))
            black_jack("Both with BlackJack!", 500, 250, grey)
            self.bankroll += self.bet
            pygame.draw.rect(gameDisplay, background_color, pygame.Rect(350, 70, 500, 90))

            time.sleep(3)
            self.play_or_exit()
        elif self.player.value == 21:
            gameDisplay.blit(show_dealer_card, (510, 200))
            black_jack("You got BlackJack!", 500, 250, cyan)
            self.bankroll += int(self.bet * 2.5)
            pygame.draw.rect(gameDisplay, background_color, pygame.Rect(350, 70, 500, 90))

            time.sleep(3)
            self.play_or_exit()
        elif self.dealer.value == 21:
            gameDisplay.blit(show_dealer_card, (510, 200))
            black_jack("Dealer has BlackJack!", 500, 250, red)
            pygame.draw.rect(gameDisplay, background_color, pygame.Rect(350, 70, 500, 90))

            time.sleep(3)
            game_texts(f'New_Bankroll: {self.bankroll}', 800, 100)
            self.play_or_exit()

    def deal(self):
        self.in_game = True

        if self.bet == 0:
            game_texts("Place a bet first!", 800, 50)
            return
        
        if self.bet > self.bankroll:
            pygame.draw.rect(gameDisplay, background_color, pygame.Rect(350, 50, 500, 90))
            game_texts("Not enough funds!", 500, 50)
            return

        self.bankroll -= self.bet

        pygame.draw.rect(gameDisplay, background_color, pygame.Rect(350, 70, 500, 90))
        game_texts(f'Bankroll: {self.bankroll}', 500, 90)

        for i in range(2):
            self.dealer.add_card(self.deck.deal())
            self.player.add_card(self.deck.deal())

        self.dealer.display_cards()
        self.player.display_cards()

        self.player_card = len(self.player.card_img) - 1

        dealer_card_1 = pygame.image.load('img/' + self.dealer.card_img[0] + '.png').convert()
        dealer_card_2 = pygame.image.load('img/back.png').convert()
            
        player_card_1 = pygame.image.load('img/' + self.player.card_img[0] + '.png').convert()
        player_card_2 = pygame.image.load('img/' + self.player.card_img[1] + '.png').convert()

        
        game_texts("Dealer's hand is:", 550, 170)

        gameDisplay.blit(dealer_card_1, (400, 200))
        gameDisplay.blit(dealer_card_2, (510, 200))

        game_texts("Your's hand is:", 500, 400)
        
        gameDisplay.blit(player_card_1, (300, 450))
        gameDisplay.blit(player_card_2, (410, 450))
        self.blackjack()
            
            

    def hit(self):
        if not self.in_game:
            return
        
        self.player.add_card(self.deck.deal())

        self.player.calc_hand()
        self.player.display_cards()

        new_card_index = len(self.player.card_img) - 1
        new_card_img = pygame.image.load('img/' + self.player.card_img[new_card_index] + '.png').convert()

        x_pos = 300 + new_card_index * 110
        y_pos = 450
        gameDisplay.blit(new_card_img, (x_pos, y_pos))

        # Bust check
        if self.player.value > 21:
            show_dealer_card = pygame.image.load('img/' + self.dealer.card_img[1] + '.png').convert()
            gameDisplay.blit(show_dealer_card, (510, 200))
            game_finish("You Busted!", 500, 250, red)

            time.sleep(3)
            game_texts(f'New_Bankroll: {self.bankroll}', 800, 100)
            self.play_or_exit()
        else:
            self.blackjack()
                      
    def stand(self):
        if not self.in_game:
            return
        
        # Reveal dealer's hidden card
        show_dealer_card = pygame.image.load('img/' + self.dealer.card_img[1] + '.png').convert()
        gameDisplay.blit(show_dealer_card, (510, 200))
        pygame.display.update()
        time.sleep(1)

        # Dealer keeps hitting until 17 or more
        self.dealer.calc_hand()

        while self.dealer.value < 17:

            self.dealer.add_card(self.deck.deal())
            self.dealer.display_cards()

            new_card_index = len(self.dealer.card_img) - 1
            new_card_img = pygame.image.load('img/' + self.dealer.card_img[new_card_index] + '.png').convert()
            x_pos = 400 + new_card_index * 110
            y_pos = 200
            gameDisplay.blit(new_card_img, (x_pos, y_pos))
            pygame.display.update()
            time.sleep(1)

            self.dealer.calc_hand()

            if self.dealer.value > 21:
                break

        self.player.calc_hand()

        if self.dealer.value > 21:
            game_finish("Dealer Busts! You Win!", 500, 250, cyan)
            self.bankroll += (self.bet * 2)
            pygame.draw.rect(gameDisplay, background_color, pygame.Rect(350, 70, 500, 90))

        elif self.player.value > self.dealer.value:
            game_finish("You Won!", 500, 250, cyan)
            self.bankroll += (self.bet * 2)
            pygame.draw.rect(gameDisplay, background_color, pygame.Rect(350, 70, 500, 90))

        elif self.player.value < self.dealer.value:
            game_finish("Dealer Wins!", 500, 250, red)
        else:
            game_finish("It's a Tie!", 500, 250, dark_grey)
            self.bankroll += self.bet
            pygame.draw.rect(gameDisplay, background_color, pygame.Rect(350, 70, 500, 90))

        time.sleep(3)
        game_texts(f'New_Bankroll: {self.bankroll}', 800, 100)
        self.play_or_exit()
    
    def exit(self):
        sys.exit()
    
    def play_or_exit(self):
        game_texts("Play again press Deal!", 200, 60)
        time.sleep(2)

        self.in_game = False
        self.player.value = 0
        self.dealer.value = 0
        self.deck = Deck()
        self.dealer = Hand()
        self.player = Hand()
        self.deck.shuffle()
        self.bet = 0

        # pygame.draw.rect(gameDisplay, background_color, pygame.Rect(350, 70, 500, 90))
        
        gameDisplay.fill(background_color)
        pygame.draw.rect(gameDisplay, grey, pygame.Rect(0, 0, 250, 700))
        pygame.display.update()

        
play_blackjack = Play()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        button("Deal", 30, 100, 150, 50, light_slate, dark_slate, play_blackjack.deal)
        button("Bet 50", 30, 200, 150, 50, light_slate, dark_slate, lambda: play_blackjack.place_bet(50))
        button("Bet 100", 30, 260, 150, 50, light_slate, dark_slate, lambda: play_blackjack.place_bet(100))
        button("Bet 200", 30, 320, 150, 50, light_slate, dark_slate, lambda: play_blackjack.place_bet(200))
        button("Hit", 30, 420, 150, 50, light_slate, dark_slate, play_blackjack.hit)
        button("Stand", 30, 520, 150, 50, light_slate, dark_slate, play_blackjack.stand)
        button("EXIT", 30, 620, 150, 50, light_slate, dark_red, play_blackjack.exit)
    
    
    pygame.display.flip()
