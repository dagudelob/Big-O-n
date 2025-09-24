import random
import collections

PALOS = ['♥️', '♠️', '♣️', '♦️'] 
VALORES = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"] 

def generate_deck():
    """Generate 52 Deck card."""
    return [f"{valor}{palo}" for palo in PALOS for valor in VALORES]

def get_cards(deck, num_cards):
    """Get a number of cards from the deck."""
    if num_cards > len(deck):
        raise ValueError("Not enough cards in the deck")

    hand = random.sample(deck, num_cards)
    for card in hand:
        deck.remove(card)
    return hand

def main(deck_size, tries):
    hands = []

    for _ in range(tries):
        deck = generate_deck()
        cards = get_cards(deck, deck_size)
        hands.append(cards)

    # Calculate probabilities for each hand type
    pair_counts = [has_pair(hand) for hand in hands]
    trio_counts = [has_three_of_a_kind(hand) for hand in hands]
    flush_counts = [has_flush(hand) for hand in hands]
    straight_counts = [has_straight(hand) for hand in hands]
    royal_flush_counts = [has_royal_flush(hand) for hand in hands]

    pair_prob = sum(pair_counts) / tries
    trio_prob = sum(trio_counts) / tries
    flush_prob = sum(flush_counts) / tries
    straight_prob = sum(straight_counts) / tries
    royal_flush_prob = sum(royal_flush_counts) / tries

    print(f'Probabilities after {tries} simulations of {deck_size}-card hands:')
    print(f'Pair: {pair_prob:.4f}')
    print(f'Three of a kind: {trio_prob:.4f}')
    print(f'Flush: {flush_prob:.4f}')
    print(f'Straight: {straight_prob:.4f}')
    print(f'Royal Flush: {royal_flush_prob:.4f}')

def has_pair(hand):
    """Check if hand has at least one pair."""
    values = []
    for card in hand:
        for suit in PALOS:
            if card.endswith(suit):
                val = card[:-len(suit)]
                values.append(val)
                break
    value_counts = collections.Counter(values)
    return any(count >= 2 for count in value_counts.values())

def has_three_of_a_kind(hand):
    """Check if hand has three of a kind."""
    values = []
    for card in hand:
        for suit in PALOS:
            if card.endswith(suit):
                val = card[:-len(suit)]
                values.append(val)
                break
    value_counts = collections.Counter(values)
    return any(count >= 3 for count in value_counts.values())

def has_flush(hand):
    """Check if hand has all cards of the same suit."""
    if len(hand) < 5:
        return False

    suits = []
    for card in hand:
        for suit in PALOS:
            if card.endswith(suit):
                suits.append(suit)
                break

    return len(set(suits)) == 1

def has_straight(hand):
    """Check if hand has a straight (consecutive values)."""
    if len(hand) < 5:
        return False

    # Extract values and convert to numbers
    value_map = {"A": 14, "K": 13, "Q": 12, "J": 11, "10": 10, "9": 9, "8": 8, "7": 7, "6": 6, "5": 5, "4": 4, "3": 3, "2": 2}

    # Parse card values properly - remove the suit (emoji characters)
    values = []
    for card in hand:
        # Remove the suit by finding the last occurrence of a suit character
        for suit in PALOS:
            if card.endswith(suit):
                val = card[:-len(suit)]
                values.append(val)
                break

    numeric_values = sorted([value_map[val] for val in values])

    # Check for regular straight
    for i in range(len(numeric_values) - 4):
        if (numeric_values[i+4] - numeric_values[i] == 4 and
            len(set(numeric_values[i:i+5])) == 5):  # Ensure no duplicates
            return True

    # Check for wheel straight (A-2-3-4-5)
    if set(numeric_values) == {14, 2, 3, 4, 5}:
        return True

    return False

def has_royal_flush(hand):
    """Check if hand has a royal flush (A-K-Q-J-10 same suit)."""
    if len(hand) < 5:
        return False

    # Check if all cards have the same suit
    suits = []
    for card in hand:
        for suit in PALOS:
            if card.endswith(suit):
                suits.append(suit)
                break

    if len(set(suits)) != 1:
        return False

    # Parse card values properly
    values = []
    for card in hand:
        for suit in PALOS:
            if card.endswith(suit):
                val = card[:-len(suit)]
                values.append(val)
                break

    value_map = {"A": 14, "K": 13, "Q": 12, "J": 11, "10": 10}
    try:
        numeric_values = [value_map[val] for val in values]
        return set(numeric_values) == {10, 11, 12, 13, 14}
    except KeyError:
        return False

def pairs(deck):
    """Count pairs in the deck (legacy function)."""
    values = [card[:-1] for card in deck]
    value_counts = collections.Counter(values)
    pairs = sum(count // 2 for count in value_counts.values())
    return pairs

if __name__ == "__main__":
    # deck = generate_deck()
    # print(f' {deck} \n' )
    # print(f' {get_cards(deck, 5)} \n')

    try:
        mano = int(input("Number of cards: "))
        tries = int(input("Number of tries: "))
    except EOFError:
        # Use default values for non-interactive testing
        mano = 5
        tries = 10000
        print("Using default values: 5 cards, 10000 tries")

    main(mano, tries)