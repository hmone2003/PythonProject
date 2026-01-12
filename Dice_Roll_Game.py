#dice roll game (mini project)
#player , computer
#finite game
import random

def rolled_dice():
            die1 = random.randint(1,6)
            die2 = random.randint(1,6)
            die_result = die1 + die2
            return die_result


def dice_game():
     player_points = 50
     computer_points = 50
     round = 1

     print("*" * 60)
     print("\t\tWelcome to Pollen's Dice Game")
     print("=" * 60)

     while True:
        print(f"Round  : {round} | Player's point : {player_points} | Computer's points : {computer_points}")
        print("=" * 60)

        bet = int(input("Please enter your bet points  : "))

       

        player_result = rolled_dice()
        computer_result = rolled_dice()

        print(f"\n Player result : {player_result} | Computer result : {computer_result}")
        print("=" * 60)
        if player_result > computer_result:
            print("You win this round!")
            player_points = player_points + bet
            computer_points = computer_points - bet
        elif player_result < computer_result:
            print("You lose this round!")
            player_points = player_points - bet
            computer_points = computer_points + bet
            
        else:
            print("Tile!")
        print("=" * 60)

        if player_points <= 0 or computer_points <= 0:
            print(f"Player : {player_points} | Computer : {computer_points}")
            print("Game over!")
            print("=" * 60)
            if player_points > 0:
                print("You win this game!")
                break
            else:
                print("You lose this game!")
                break
        round = round + 1
try:
    dice_game()
except ValueError:
    print("Please enter a number!")
    dice_game()
except Exception:
     print("Please restart the program!")
     exit(1)