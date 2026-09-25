import random
grid = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
def display():
    print(grid[0] + " | " + grid[1] + " | " + grid[2])
    print("---------")
    print(grid[3] + " | " + grid[4] + " | " + grid[5])
    print("---------")
    print(grid[6] + " | " + grid[7] + " | " + grid[8])
def check(p):
    if grid[0] == p and grid[1] == p and grid[2] == p:
        return True
    if grid[3] == p and grid[4] == p and grid[5] == p:
        return True
    if grid[6] == p and grid[7] == p and grid[8] == p:
        return True
    if grid[0] == p and grid[3] == p and grid[6] == p:
        return True
    if grid[1] == p and grid[4] == p and grid[7] == p:
        return True
    if grid[2] == p and grid[5] == p and grid[8] == p:
        return True
    if grid[0] == p and grid[4] == p and grid[8] == p:
        return True
    if grid[2] == p and grid[4] == p and grid[6] == p:
        return True
    return False
player = "X"
while True:
    if player == "X":
        display()
        pos = int(input("Enter your position (0-8): "))

        if pos < 0 or pos > 8:
            print("INVALID!! Out of bounds.")
            continue
        if grid[pos] == " ":
            grid[pos] = player
        else:
            print("INVALID!! Spot taken.")
            continue
    else:
        print("\nComputer's turn (O)...")
        while True:
            pos = random.randint(0, 8)
            if grid[pos] == " ":
                grid[pos] = player
                break
    if check(player) == True:
        display()
        if player == "X":
            print("You win!")
        else:
            print("Computer wins!")
        break
    if " " not in grid:
        display()
        print("It's a tie!")
        break
    if player == "X":
        player = "O"
    else:
        player = "X"
