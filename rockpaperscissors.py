from operator import index
import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
selections = [rock, paper, scissors]
choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors: "))
ai_choice = random.choice(selections)

if choice == 0:
    print(rock)
elif choice == 1:
    print(paper)
elif choice == 2:
    print(scissors)

print("Computer chose:")
print(ai_choice)
ai_choice = selections.index(ai_choice)

if choice == ai_choice:
    print("That's a tie!")
elif choice == 0 and ai_choice == 1:
    print("You loose!")
elif choice == 1 and ai_choice == 2:
    print("You loose!")
elif choice == 2 and ai_choice == 0:
    print("You loose!")
else:
    print("You win1!")
