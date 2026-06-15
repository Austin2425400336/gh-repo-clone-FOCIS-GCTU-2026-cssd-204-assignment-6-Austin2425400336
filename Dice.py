# File: dice.py
# Description: Simulates a simplified version of the casino dice game
#              craps for a user-specified number of rounds, and reports
#              how many rounds the player won and the maximum number of
#              rolls used in any single round.
# Assignment Number: 6
#
# Name: ASEM AUSTIN MAKAFUI
# SID:  2425400336
# Email: 2425400336@live.gctu.edu.gh
# Grader: AUSTIN
#
# On my honor, ASEM AUSTIN MAKAFUI, this programming assignment is my own work
# and I have not provided this code to any other student.

import random

print("This program simulates the dice game of craps.")

set_seed = input("Do you want to set the seed? Enter y for yes, anything else for no: ")

if set_seed == "y":
    seed_value = int(input("Enter an int for the initial seed: "))
    random.seed(seed_value)

num_rounds = int(input("Enter the number of rounds to run: "))

wins = 0
max_rolls = 0

round_count = 0
while round_count < num_rounds:
    rolls_this_round = 1

    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2

    if total == 7 or total == 11:
        # Player wins on the initial roll.
        wins = wins + 1
    elif total == 2 or total == 3 or total == 12:
        # Player loses on the initial roll.
        pass
    else:
        # The initial roll becomes "the point".
        point = total
        won_round = False
        lost_round = False

        while not won_round and not lost_round:
            die1 = random.randint(1, 6)
            die2 = random.randint(1, 6)
            total = die1 + die2
            rolls_this_round = rolls_this_round + 1

            if total == 7:
                lost_round = True
            elif total == point:
                won_round = True

        if won_round:
            wins = wins + 1

    if rolls_this_round > max_rolls:
        max_rolls = rolls_this_round

    round_count = round_count + 1

# Determine singular vs. plural wording for "time(s)" and "round(s)".
if wins == 1:
    win_word = "time"
else:
    win_word = "times"

if num_rounds == 1:
    round_word = "round"
else:
    round_word = "rounds"

print("Player won " + str(wins) + " " + win_word + " in " + str(num_rounds) + " " + round_word + ".")
print("Maximum number of rolls in a round = " + str(max_rolls))


# 1. Does the simulation support the idea that in the long run, casinos
#    come out the winner? Why or why not?
#
#    Yes. Across very large numbers of rounds (e.g., 10,000,000), the
#    player wins only about 49.3% of the time, which is slightly less
#    than 50%. Because a player's even-money bet only breaks even when
#    they win exactly half the time, winning slightly less than half
#    the time means that, on average, the player loses more money than
#    they win. Over a huge number of bets, that small edge (roughly
#    1.4 percentage points) accumulates into a steady profit for the
#    casino, which is exactly what the simulation shows.
#
# 2. Assume you have $2,000. You can simply keep the money or play craps
#    at a casino. If you play craps, each round you must bet $10 and you
#    must play until you run out of money or have completed 500 games.
#    Would you choose to keep the $2,000 and not play or play craps as
#    described? Why or why not?
#
#    I would choose to keep the $2,000. Since the player wins only about
#    49.3% of the time, the expected value of each $10 bet is slightly
#    negative (roughly -$0.14 per bet). Over 500 rounds, that adds up to
#    an expected loss of around $70, plus there is real risk of larger
#    losses (or of going broke before finishing all 500 rounds). Since
#    the "keep the money" option guarantees I still have exactly $2,000
#    with zero risk, and playing has a negative expected return, keeping
#    the money is the better choice.