players = ["A", "B", "C", "D", "E"]
num_passes = 2

while len(players) > 1:
    # pass the potato num_passes times
    for _ in range(num_passes):
        players.append(players.pop(0))  # enqueue(dequeue())
    
    # eliminate the person holding the potato
    eliminated = players.pop(0)
    print(f"Eliminated: {eliminated}")

# winner
print("Winner:", players[0])
