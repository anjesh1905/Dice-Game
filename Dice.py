import random
print("Dice Game - Player 1 vs Player 2")

input("Player 1. Press Enter for throw the dice:")
p1=random.randint(1,6)
print("Player 1 got:",p1)

input("Player 2. Press Enter for throw the dice:")
p2=random.randint(1,6)
print("Player 2 got:",p2)

if p1>p2:
    print("🏆Player 1 Win......")
elif p1<p2:
    print("🏆Player 2 win.....")
else:
    print("Match Tie.....")
    
