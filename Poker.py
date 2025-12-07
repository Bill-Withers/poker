import random as rand
deck = ["2S","3S","4S","5S","6S","7S","8S","9S","TS","JS","KS","QS","AS","2H","3H","4H","5H","6H","7H","8H","9H","TH","JH","KH","QH","AH","2C","3C","4C","5C","6C","7C","8C","9C","TC","JC","KC","QC","AC","2D","3D","4D","5D","6D","7D","8D","9D","TD","JD","KD","QD","AD"]


class Card:
	def __init__(self,rank,suit):
		self.rank = rank
		if rank == "T":
			self.value = 10
		elif rank == "A":
			self.value = 11
		else:
			self.value = rank
		self.suit = suit
	def reassign_ace_value(self):
		if self.value == 11:
			self.value = 1
	def return_value(self):
		return self.value
	def return_suit(self):
		return self.suit
class Player:
	def __init__(self):
		self.coins = 100
		self.cards = []
		self.suits = []
		self.values = []
		self.flush = False
		self.straight = False
	def ante(self):
		self.coins -= 10
	def get_coins(self):
		return self.coins
	def get_cards(self):
		return self.cards
	def get_suits(self):
		return self.suits
	def get_values(self):
		return self.values
	def empty_hand(self):
		self.cards = []
		self.suits = []
		self.values = []
	def determine_hand(self):
		if len(set(self.suits)) == 1:
			self.flush = True
def shuffle_deck():
	rand.shuffle(deck)
def antes(a,b):
	a.ante()
	b.ante()
def deal(a,b):
	a.extend(deck[0:5])
	b.extend(deck[5:10])
def assign_values(a,b):
	for i in a.get_cards():
		card = Card(i[0],i[1])
		a.get_values().append(card.return_value())
		a.get_suits().append(card.return_suit())
	for i in b.get_cards():
		card = Card(i[0],i[1])
		b.get_values().append(card.return_value())
		b.get_suits().append(card.return_suit())

def main():
	player1 = Player()
	player2 = Player()
	while player1.get_coins() > 0 and player2.get_coins() > 0:
		antes(player1,player2)
		shuffle_deck()
		deal(player1.get_cards(),player2.get_cards())
		assign_values(player1,player2)
		print(player1.get_suits(),player1.get_values())
		print(player2.get_suits(), player2.get_values())
		player1.determine_hand()
		player2.determine_hand()
		print(player1.flush)
		print(player2.flush)
		player1.empty_hand()
		player2.empty_hand()



main()


