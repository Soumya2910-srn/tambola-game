import random
import time
print("Welcome to Tambola Match Game")
p = int(input("Enter number of players: "))
s = list(range(1, 91))
random.shuffle(s)
pd = {}
for i in range(1, p + 1):
    ticket = set(random.sample(range(1, 91), 15))
    pd[f"Player {i}"] = ticket
    print(f"\nPlayer {i} Ticket:", ticket)

match = {player: 0 for player in pd}
print("\nGame Started! Numbers are being called...\n")
winner = None
for num in s:
    print("System called:", num)
    time.sleep(0.5)
    for player, ticket in pd.items():
        if num in ticket:
            match[player] += 1
            print(f"{player} matched {num} (Total Matches: {match[player]})")
            if match[player] == 5:
                winner = player
                break
    if winner:
        break
print("\nRESULT")
if winner:
    print(f"{winner} WON by matching 5 numbers first!")
else:
    print("No player matched 5 numbers. No Winner.")
