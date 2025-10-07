import itertools
import random

# Generate all 52 cards using itertools
def generate_deck():
    suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10',
             'Jack', 'Queen', 'King', 'Ace']
    
    # Create full deck using Cartesian product
    deck = list(itertools.product(ranks, suits))
    return deck

def shuffle_deck(deck):
    random.shuffle(deck)
    return deck

def display_cards(deck, num_cards):
    if num_cards > len(deck):
        print(f"Only {len(deck)} cards available. Showing all.")
        num_cards = len(deck)
    
    print(f"\nDisplaying {num_cards} cards:\n")
    for i in range(num_cards):
        rank, suit = deck[i]
        print(f"{rank} of {suit}")

def main():
    deck = generate_deck()
    shuffled_deck = shuffle_deck(deck)
    
    try:
        num = int(input("Enter number of cards to draw: "))
        if num < 1:
            print("Number must be at least 1.")
        else:
            display_cards(shuffled_deck, num)
    except ValueError:
        print("Invalid input. Please enter an integer.")

if __name__ == "__main__":
    main()
