// UPDATED FILE 

import random

GRID_SIZE = 4
MAX_MOVES = 12

class ParadoxGrid:
    def __init__(self):
        self.grid = [[random.randint(1, 9) for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
        self.entropy = sum(sum(row) for row in self.grid)
        self.timeline_bias = 0
        self.moves = 0

    def display(self):
        print("\n================ PARADOX GRID ================")
        for row in self.grid:
            print(" | ".join(f"{x:2}" for x in row))
        print("\nEntropy:", self.entropy)
        print("Timeline Bias:", self.timeline_bias)
        print("Moves Left:", MAX_MOVES - self.moves)

    def mutate_grid(self, x, y):
        value = self.grid[x][y]
        self.entropy -= value
        self.timeline_bias += value % 3

        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if abs(i - x) + abs(j - y) == 1:
                    self.grid[i][j] += self.timeline_bias
                    self.grid[i][j] = max(0, self.grid[i][j])

        self.grid[x][y] = 0

    def is_win(self):
        return self.entropy <= 0

    def is_game_over(self):
        return self.moves >= MAX_MOVES

def play():
    game = ParadoxGrid()

    while True:
        game.display()

        if game.is_win():
            print("\nYOU STABILIZED THE TIMELINE!")
            break

        if game.is_game_over():
            print("\nPARADOX COLLAPSE! Timeline lost.")
            break

        try:
            move = input("\nChoose cell (row col): ")
            x, y = map(int, move.split())

            if 0 <= x < GRID_SIZE and 0 <= y < GRID_SIZE:
                game.mutate_grid(x, y)
                game.moves += 1
            else:
                print("Invalid coordinates.")

        except:
            print("Enter valid input.")

if __name__ == "__main__":
    play()



