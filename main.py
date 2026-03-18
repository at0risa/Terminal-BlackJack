import random

from art import logo


def play_game():
    print(logo)
    # The function to calculate score
    def calculate_score(cards_list):
        ''' Calculate the score of a given list of cards '''
        score = sum(cards_list)
        # the Ace rule logic
        while score > 21 and 11 in cards_list:
            cards_list.remove(11)
            cards_list.append(1)
            score = sum(cards_list)
        return score

    def compare(user_score, computer_score):
        '''Compares the final score to determine the winner'''
        if user_score == computer_score:
            return "It's a draw!🙃"
        elif computer_score == 21:
            return "Computer has Blackjack! You lose!😱"
        elif user_score == 21:
            return "You have Blackjack! You win!😎"
        elif user_score > 21:
            return "You went over 21! You lose!😭"
        elif computer_score > 21:
            return "Computer went over 21! You win!😁"
        elif user_score > computer_score:
            return "You score is higher! You win!😃"
        else:
            return "Computer's score is higher. You lose!😤"

    # Initialization
    is_game_over = False
    # setup the deck
    cards  = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    # input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")


    # Deal hands
    user_cards = random.sample(cards, 2)
    computer_cards = random.sample(cards, 2)


    # Using the function to calculate the scores
    user_score = calculate_score(user_cards)
    computer_score = calculate_score(computer_cards)

    print(f"Your cards: {user_cards}, current score: {user_score}")
    print(f"Computer's first card: {computer_cards[0]}")
    # print(f"Computer`s cards: {computer_cards}")

    # BLACKJACK check

    # 3. Requirement: Detect BlackJack (Ace + 10-value card = 21)
    # In my list, 11 is the Ace
    user_has_blackjack = (user_score == 21)
    computer_has_blackjack = (computer_score == 21)

    # 4. Logic for win/loss based on a specific requirement
    if computer_has_blackjack:
        print(f"Computer has blackjack {computer_cards}! You lose.")
        is_game_over = True
    elif user_has_blackjack:
        print(f"You have blackjack {user_cards}! You win!")
        is_game_over = True
    else:
        print("No one has BlackJack. Continue play..")

    # old version of code
        # while user_score > 21 and 11 in user_cards:
        #     user_cards.remove(11)
        #     user_cards.append(1)
        #     user_score = sum(user_cards)
        #
        # while computer_score > 21 and 11 in computer_cards:
        #     computer_cards.remove(11)
        #     computer_cards.append(1)
        #     computer_score = sum(computer_cards)
        #
        # if user_score > 21:
        #     print("You went over 21! You lose.")
        #     is_game_over = True
        #
        # if computer_score > 21:
        #     print("Computer went over! You win! 😁")
        #     is_game_over = True

    # the Game Loop
    while not is_game_over:
        # Asking the user
        choice = input("Type 'y' to get another card, type 'n' to pass: ")

        # Drawing another card
        if choice == 'y':
            user_cards.append(random.choice(cards))
            user_score = calculate_score(user_cards)
            print(f"Your cards: {user_cards}, current score: {user_score}")

            if user_score > 21:
                print("You went over 21! You lose.")
                is_game_over = True
        else:
            # User typed 'n', so their turn is over
            is_game_over = True
    if user_score <= 21:
        while computer_score < 17:
            computer_cards.append(random.choice(cards))
            computer_score = calculate_score(computer_cards)

    print(f"Your final score: {user_score}, final cards: {user_cards}")
    print(f"Computer's final card: {computer_score}, final cards: {computer_cards}")

    print(compare(user_score, computer_score))

while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ") == 'y':
    play_game()
    print("\n" * 100)