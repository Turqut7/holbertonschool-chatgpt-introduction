#!/usr/bin/python3
import random
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


class Minesweeper:
    def __init__(self, width=5, height=5, mines=3):
        self.width = width
        self.height = height
        self.mines = mines
        self.field = [[0 for _ in range(self.width)] for _ in range(self.height)]
        self.revealed = [[False for _ in range(self.width)] for _ in range(self.height)]
        self.place_mines()

    def place_mines(self):
        count = 0
        while count < self.mines:
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            if self.field[y][x] != -1:
                self.field[y][x] = -1
                count += 1

    def print_board(self):
        print("   " + " ".join(str(i) for i in range(self.width)))
        for y in range(self.height):
            print(str(y) + " ", end="")
            for x in range(self.width):
                if self.revealed[y][x]:
                    if self.field[y][x] == -1:
                        print("* ", end="")
                    else:
                        print(str(self.count_mines(x, y)) + " ", end="")
                else:
                    print(". ", end="")
            print()

    def count_mines(self, x, y):
        count = 0
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                nx = x + dx
                ny = y + dy
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    if self.field[ny][nx] == -1:
                        count += 1
        return count

    def reveal(self, x, y):
        if self.revealed[y][x]:
            return True

        self.revealed[y][x] = True

        if self.field[y][x] == -1:
            return False

        if self.count_mines(x, y) == 0:
            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:
                    nx = x + dx
                    ny = y + dy
                    if 0 <= nx < self.width and 0 <= ny < self.height:
                        if not self.revealed[ny][nx]:
                            self.reveal(nx, ny)

        return True

    def play(self):
        while True:
            clear_screen()
            self.print_board()

            try:
                x = int(input("Enter x coordinate: "))
                y = int(input("Enter y coordinate: "))

                if not (0 <= x < self.width and 0 <= y < self.height):
                    print("Invalid coordinates")
                    continue

                if not self.reveal(x, y):
                    print("Boom! You hit a mine!")
                    return

                if all(self.revealed[y][x] or self.field[y][x] == -1
                       for y in range(self.height)
                       for x in range(self.width)):
                    print("Congratulations! You've won the game.")
                    return

            except ValueError:
                print("Invalid input. Please enter numbers only.")


if __name__ == "__main__":
    game = Minesweeper()
    game.play()
