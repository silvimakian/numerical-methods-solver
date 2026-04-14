# Numerical Methods Solver (Newton, Secant, Bisection)

A Python-based numerical analysis tool that solves nonlinear equations using three classical root-finding algorithms:

- Newton’s Method
- Secant Method
- Bisection Method

The project compares convergence speed, accuracy, and iteration behavior of each method.

---

## Features

- Accepts user-defined nonlinear equations
- Automatically detects a valid root interval
- Implements:
  - Newton’s Method
  - Secant Method
  - Bisection Method
- Displays full iteration process (optional verbose mode)
- Compares results in a structured table
- Tracks:
  - number of iterations
  - final root approximation
  - function value at root

---

## Important Note (VERY IMPORTANT)

This project uses `sympy` to parse and evaluate mathematical expressions.

### Input is extremely sensitive to SymPy syntax

You must enter equations using valid Python/SymPy format:
##  Example Input
- x**3-x-2
- 5*cos(x)+x*2-9
