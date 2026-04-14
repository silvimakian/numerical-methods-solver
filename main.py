import sympy as sp
import pandas as pd
from func import(
    newton_method, 
    lari_method, 
    kiselu_method, 
    find_interval) 

x_value=sp.symbols('x')
user_input=input("Input your equation: ")
y=sp.sympify(user_input)

delta=float(input("Input your delta: "))
a, b = find_interval(y, start=-10, end=10, step=0.1)

if a is not None:
    print(f"Automatic interval found: [{a}, {b}]\n")
    print("Solving the equation using all three methods: \n")
    print(f"1. Newton's method:  {newton_method(y, a, b, delta=delta)}\n")
    print(f"2. Secant method: {lari_method(y, a, b, delta=delta)}\n")
    print(f"3. Bisection method: {kiselu_method(y, a, b, delta=delta)}\n")
else:
    print("Could not find a root in the given range.")

x1, y1, it1=newton_method(y, a, b, delta=delta, verbose=False)
x2, y2, it2=lari_method(y, a, b, delta=delta, verbose=False)
x3, y3, it3=kiselu_method(y, a, b, delta=delta, verbose=False)

table={
    "Method":["Newton's method", "Secant method", "Bisection method"],
    "Iterations":[it1, it2, it3],
    "X Values": [x1, x2, x3],
    "F(x) Values":[y1, y2, y3]
}     

final_table=pd.DataFrame(table)
final_table=final_table.sort_values(by="Iterations")
print(final_table)
