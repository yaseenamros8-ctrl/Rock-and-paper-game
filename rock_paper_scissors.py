# rock paper scissors
import random

choices = ["rock", "paper", "scissors"]

computer = random.choice(choices)

player = input("choose rock or paper or scissors: ")

print("computer chosen:", computer)

if player == computer:
    print("draw")
elif player == "rock" and computer == "scissors":
    print("you win")
elif player == "paper" and computer == "rock":
    print("you win")
elif player == "scissors" and computer == "paper":
    print("you win")
else:
    print("you lose")
