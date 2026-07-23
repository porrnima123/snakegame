import tkinter as tk
import random

WIDTH = 500
HEIGHT = 500
CELL_SIZE = 20
SPEED = 120

ROWS = HEIGHT // CELL_SIZE
COLS = WIDTH // CELL_SIZE


class SnakeGame:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Snake Game")

        self.canvas = tk.Canvas(
            self.root,
            width=WIDTH,
            height=HEIGHT,
            bg="black"
        )
        self.canvas.pack()

        self.snake = [(5, 5), (4, 5), (3, 5)]
        self.direction = "Right"

        self.apple = self.new_apple()

        self.root.bind("<Up>", self.up)
        self.root.bind("<Down>", self.down)
        self.root.bind("<Left>", self.left)
        self.root.bind("<Right>", self.right)

        self.update_game()

        self.root.mainloop()

    def new_apple(self):
        while True:
            x = random.randint(0, COLS - 1)
            y = random.randint(0, ROWS - 1)
            if (x, y) not in self.snake:
                return (x, y)

    def up(self, event):
        if self.direction != "Down":
            self.direction = "Up"

    def down(self, event):
        if self.direction != "Up":
            self.direction = "Down"

    def left(self, event):
        if self.direction != "Right":
            self.direction = "Left"

    def right(self, event):
        if self.direction != "Left":
            self.direction = "Right"

    def move(self):
        x, y = self.snake[0]

        if self.direction == "Up":
            y -= 1
        elif self.direction == "Down":
            y += 1
        elif self.direction == "Left":
            x -= 1
        elif self.direction == "Right":
            x += 1

        new_head = (x, y)

        if (
            x < 0 or x >= COLS or
            y < 0 or y >= ROWS or
            new_head in self.snake
        ):
            return False

        self.snake.insert(0, new_head)

        if new_head == self.apple:
            self.apple = self.new_apple()
        else:
            self.snake.pop()

        return True

    def draw(self):
        self.canvas.delete("all")

        # Draw Apple
        ax, ay = self.apple
        self.canvas.create_oval(
            ax * CELL_SIZE,
            ay * CELL_SIZE,
            (ax + 1) * CELL_SIZE,
            (ay + 1) * CELL_SIZE,
            fill="red",
            outline="red"
        )

        # Draw Snake
        for x, y in self.snake:
            self.canvas.create_rectangle(
                x * CELL_SIZE,
                y * CELL_SIZE,
                (x + 1) * CELL_SIZE,
                (y + 1) * CELL_SIZE,
                fill="red",
                outline="red"
            )

        # Score
        self.canvas.create_text(
            50,
            15,
            text=f"Score: {len(self.snake)-3}",
            fill="white",
            font=("Arial", 14, "bold")
        )

    def update_game(self):
        if self.move():
            self.draw()
            self.root.after(SPEED, self.update_game)
        else:
            self.canvas.create_text(
                WIDTH // 2,
                HEIGHT // 2,
                text="GAME OVER",
                fill="white",
                font=("Arial", 28, "bold")
            )


if __name__ == "__main__":
    SnakeGame()