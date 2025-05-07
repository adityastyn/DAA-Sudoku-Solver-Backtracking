import tkinter as tk
from tkinter import messagebox
import random

def is_valid(grid, row, col, num):
    for i in range(9):
        if grid[row][i] == num or grid[i][col] == num:
            return False
    box_x, box_y = (row // 3) * 3, (col // 3) * 3
    for i in range(3):
        for j in range(3):
            if grid[box_x + i][box_y + j] == num:
                return False
    return True

def solve_sudoku(grid):
    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                nums = list(range(1, 10))
                random.shuffle(nums)
                for num in nums:
                    if is_valid(grid, row, col, num):
                        grid[row][col] = num
                        if solve_sudoku(grid):
                            return True
                        grid[row][col] = 0
                return False
    return True

def generate_sudoku(difficulty="medium"):
    grid = [[0] * 9 for _ in range(9)]
    solve_sudoku(grid)
    solution = [row[:] for row in grid]
    clues = {"easy": 40, "medium": 30, "hard": 20}[difficulty]
    for _ in range(81 - clues):
        row, col = random.randint(0, 8), random.randint(0, 8)
        while grid[row][col] == 0:
            row, col = random.randint(0, 8), random.randint(0, 8)
        grid[row][col] = 0
    return grid, solution

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Interactive Sudoku Solver")
        self.difficulty = "medium"
        self.new_puzzle()

    def new_puzzle(self):
        self.board, self.solution = generate_sudoku(self.difficulty)
        self.create_grid()

    def create_grid(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        self.entries = [[None] * 9 for _ in range(9)]
        colors = colors = [["light blue", "light blue", "light blue", "light yellow", "light yellow", "light yellow", "light pink", "light pink", "light pink"],
                        ["light blue", "light blue", "light blue", "light yellow", "light yellow", "light yellow", "light pink", "light pink", "light pink"],
                        ["light blue", "light blue", "light blue", "light yellow", "light yellow", "light yellow", "light pink", "light pink", "light pink"],
                        ["light yellow", "light yellow", "light yellow", "light pink", "light pink", "light pink", "light blue", "light blue", "light blue"],
                        ["light yellow", "light yellow", "light yellow", "light pink", "light pink", "light pink", "light blue", "light blue", "light blue"],
                        ["light yellow", "light yellow", "light yellow", "light pink", "light pink", "light pink", "light blue", "light blue", "light blue"],
                        ["light pink", "light pink", "light pink", "light blue", "light blue", "light blue", "light yellow", "light yellow", "light yellow"],
                        ["light pink", "light pink", "light pink", "light blue", "light blue", "light blue", "light yellow", "light yellow", "light yellow"],
                        ["light pink", "light pink", "light pink", "light blue", "light blue", "light blue", "light yellow", "light yellow", "light yellow"]]


        for row in range(9):
            for col in range(9):
                entry = tk.Entry(self.root, width=3, font=('Arial', 18), justify='center', bg=colors[row][col], bd=1, relief="solid")
                entry.grid(row=row, column=col, ipadx=10, ipady=10, sticky="nsew")
                if self.board[row][col] != 0:
                    entry.insert(0, str(self.board[row][col]))
                    entry.config(state='disabled', disabledforeground='black')
                self.entries[row][col] = entry

        button_frame = tk.Frame(self.root)
        button_frame.grid(row=9, column=0, columnspan=9, pady=10)

        tk.Button(button_frame, text="Check", command=self.check_solution).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Hint", command=self.give_hint).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Reset", command=self.reset_board).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Final Solution", command=self.show_solution).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Clear All", command=self.clear_board).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="New Puzzle", command=self.new_puzzle).pack(side=tk.LEFT, padx=5)

        difficulty_frame = tk.Frame(self.root)
        difficulty_frame.grid(row=10, column=0, columnspan=9, pady=5)

        tk.Label(difficulty_frame, text="Select Difficulty:").pack(side=tk.LEFT)
        for level in ["easy", "medium", "hard"]:
            tk.Button(difficulty_frame, text=level.capitalize(), command=lambda l=level: self.set_difficulty(l)).pack(side=tk.LEFT, padx=5)

    def set_difficulty(self, level):
        self.difficulty = level
        self.new_puzzle()

    def check_solution(self):
        all_correct = True  # Track if all numbers are correct
        for row in range(9):
            for col in range(9):
                value = self.entries[row][col].get().strip()  # Get user input
                if value.isdigit():  # Check if it's a valid number
                    if int(value) == self.solution[row][col]:  
                        self.entries[row][col].config(fg="green")  # Correct → Green
                    else:
                        self.entries[row][col].config(fg="red")  # Incorrect → Red
                        all_correct = False
                elif value == "":  # If it's empty, reset color
                    self.entries[row][col].config(fg="black")

    # Show dialog box
        messagebox.showinfo("Check Result", "Correct = Green\nIncorrect = Red")


    def give_hint(self):
        for row in range(9):
            for col in range(9):
                if self.entries[row][col].get() == "":
                    self.entries[row][col].insert(0, str(self.solution[row][col]))
                    self.entries[row][col].config(fg="black")
                    return

    def reset_board(self):
        for row in range(9):
            for col in range(9):
                if self.board[row][col] == 0:
                    self.entries[row][col].delete(0, tk.END)

    def show_solution(self):
        for row in range(9):
            for col in range(9):
                if self.board[row][col] == 0:  # Only change blank spaces
                    self.entries[row][col].delete(0, tk.END)
                    self.entries[row][col].insert(0, str(self.solution[row][col]))
                    self.entries[row][col].config(fg="blue")  # Set text color to blue


    def clear_board(self):
        for row in range(9):
            for col in range(9):
                self.entries[row][col].delete(0, tk.END)

root = tk.Tk()
app = SudokuGUI(root)
root.mainloop()
