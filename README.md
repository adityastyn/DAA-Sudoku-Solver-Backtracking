<p align="center">
  <a href="https://adityastyn-portfolio.vercel.app/#/projects"><img src=".github/assets/banner.svg" alt="Sudoku Solver" width="100%"></a>
</p>

<p align="center">
  <img src=".github/assets/stack.svg" alt="Python · Tkinter · Backtracking" height="36">
</p>

<p align="center">
  <b>Sudoku Solver</b> — Sudoku generator and solver using recursive backtracking, with a Tkinter GUI (Design and Analysis of Algorithms).
  <br><br>
  <a href="https://adityastyn-portfolio.vercel.app"><b>Portfolio</b></a> &nbsp;·&nbsp; <a href="https://github.com/adityastyn"><b>GitHub</b></a> &nbsp;·&nbsp; <a href="https://linkedin.com/in/aditya-satyanarayanan"><b>LinkedIn</b></a>
</p>

---

<!-- body -->
## Overview

A Sudoku game and solver built for **Design and Analysis of Algorithms**. Puzzles are generated and solved with **recursive backtracking**, and played through a **Tkinter** GUI.

## The algorithm

```
solve(grid):
    find the next empty cell
    for n in shuffled(1..9):
        if is_valid(grid, row, col, n):     # row, column and 3×3 box check
            place n
            if solve(grid): return True
            undo                            # backtrack
    return False                            # no number fits: go back
```

- **Worst case:** O(9^m) for m empty cells; pruning by `is_valid` makes typical puzzles near-instant.
- Shuffling candidates lets the same solver **generate** new, random complete grids.

## Run

```bash
python sudoku.py
```
<!-- /body -->

---

<p align="center">
  <a href="https://adityastyn-portfolio.vercel.app"><img src=".github/assets/footer.svg" alt="Aditya Satyanarayanan · portfolio" width="100%"></a>
</p>
