import numpy as np
import os
import time
import curses

class Snake:
    def __init__(self):
        self.head = (2, 3)
        self.body = [(2, 2), (2, 1), (1,1)]

    def move(self, direction, fruitPos):
        futureHead = (self.head[0] + direction[0], self.head[1] + direction[1])
        fruitEat = self.checkFruit(futureHead, fruitPos) # Check if fruit is eaten
        self.body.insert(0, self.head)
        if fruitEat:
            self.body.append(self.body[-1])
        else:
            self.body.pop()
        self.head = (self.head[0] + direction[0], self.head[1] + direction[1])

        return fruitEat
    
    def checkFruit(self, futureHead, fruit):
        # If future head is same position as fruit, return True
        if futureHead == fruit:
            print(futureHead, fruit)
            return True
        return False
    
class Board:
    def __init__(self):
        self.snake = Snake()
        self.size = 15
        self.grid = np.zeros((self.size, self.size), dtype=int)
        self.food = (2,7)

    def printBoard(self, stdscr):
        stdscr.clear()
        for i in range(self.size):
            row_str = ""
            for j in range(self.size):
                if (i, j) == self.snake.head:
                    row_str += "H "
                elif (i, j) in self.snake.body:
                    row_str += "S "
                elif (i, j) == self.food:
                    row_str += "F "
                else:
                    if i == 0 or i == self.size - 1 or j == 0 or j == self.size - 1:
                        row_str += "# "
                    else:
                        row_str += ". "
            stdscr.addstr(i, 0, row_str)
        stdscr.refresh()
    
    def spawnFood(self):
        while True:
            new_food = (np.random.randint(1, self.size - 1), np.random.randint(1, self.size - 1))
            if new_food != self.snake.head and new_food not in self.snake.body:
                self.food = new_food
                break


class Game:
    def __init__(self):
        self.board = Board()
        self.gameOver = False
        self.lastDirection = (0, 1)  # Initially moving right
    
    def reset(self):
        self.board = Board()
    
    def move(self, direction=None):
        if direction is None:
            direction = self.lastDirection
        fruitEaten = self.board.snake.move(direction, self.board.food)
        self.lastDirection = direction
        if self.checkCollision():
            self.gameOver = True
        if fruitEaten:
            self.board.spawnFood()
    
    def checkCollision(self):
        head = self.board.snake.head
        if head[0] == 0 or head[0] == self.board.size - 1 or head[1] == 0 or head[1] == self.board.size - 1:
            return True
        if head in self.board.snake.body:
            return True
        return False

def main(stdscr):
    game = Game()
    stdscr.nodelay(True)
    game.board.printBoard(stdscr)
    direction = (0, 1)  # Start moving right
    while not game.gameOver:
        key = stdscr.getch()
        if key == curses.KEY_UP:
            direction = (-1, 0)
        elif key == curses.KEY_DOWN:
            direction = (1, 0)
        elif key == curses.KEY_LEFT:
            direction = (0, -1)
        elif key == curses.KEY_RIGHT:
            direction = (0, 1)
        game.move(direction)
        game.board.printBoard(stdscr)
        time.sleep(.7)
        if game.gameOver:
            print("Game Over!")
            break

if __name__ == "__main__":
    curses.wrapper(main)