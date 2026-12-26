#----------Libraries----------#
import random 
#----------Code----------#
#-----Functions-----#
def valueCalc(cards):
    value = 0
    for i in range(len(cards)): #Calculating player value
        if isinstance(cards[i], int):
            value+=cards[i]
        else:
            if cards[i] == 'A':
                if (value+11) > 21:
                    value+=1
                else:
                    value+=11
            else:
                value+=10
    return value
def hit(cards,set):
    cards.append(random.choice(set))
def bustcheck(value):
    if value>21:
        return True
def blackjackcheck(value):
    if value==21:
        return True
#-----Constants-----#
cards = [2,3,4,5,6,7,8,9,10,'J','K','Q','A']
player_cards = []
dealer_cards = []
player_value = 0
dealer_value = 0
#-----Dealing cards-----#
for i in range(2): #Distributing cards
    player_cards.append(random.choice(cards))
    dealer_cards.append(random.choice(cards))
print(f"{dealer_cards}\n{player_cards}")
player_value = valueCalc(player_cards)
dealer_value = valueCalc(dealer_cards)
print(dealer_value,player_value)
#-----Player Turn-----#
while True:
    if bustcheck(player_value):
        print("Player busted")
        break
    else:
        if blackjackcheck(player_value):
            print("Player won by blackjack")
            break
        else:
            play = input("Hit or stand?\n")
            if play.lower()=='hit':
                hit(player_cards,set=cards)
                player_value = valueCalc(player_cards)
            elif play.lower()=='stand':
                break
            else:
                print("Enter hit or stand")
        print(player_cards)
#-----Dealer Turn-----#
if bustcheck(player_value) or blackjackcheck(player_value):
    pass
else:
    while dealer_value<17:
        hit(dealer_cards,set=cards)
        dealer_value = valueCalc(dealer_cards)
    if bustcheck(dealer_value):
        print("Dealer busted")
    else:
        if blackjackcheck(dealer_value):
            print("Dealer Won by blackjack")
#-----Final turn-----#
if bustcheck(player_value) or bustcheck(dealer_value) or blackjackcheck(dealer_value) or blackjackcheck(player_value):
    pass
else: 
    if(player_value<dealer_value):
        print("Dealer Wins")
    elif player_value==dealer_value:
        print("Draw")
    else:
        print("Player Wins")