import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sympy as sp
import random




def derivative(y_sample):

    x_sample=sp.symbols('x')
    y_prime=sp.diff(y_sample, x_sample)
    return y_prime

def func(y_sample1, n):
    x=sp.symbols('x')
    f_n=y_sample1.subs(x, n)
    f_n=f_n.evalf()
    return f_n

def find_interval(y_expr, start=-100, end=100, step=0.5):
    x = sp.symbols('x')
    f = sp.lambdify(x, y_expr, "numpy")
    
    a = start
    while a < end:
        b = a + step
        try:
            if f(a) * f(b) <= 0:
                return round(a, 4), round(b,4)
        except (ValueError, ZeroDivisionError):
            pass
        a = b
        
    return None, None

def newton_method(y_sample1, a, b, delta=0.01, verbose=True):
    X=[]
    j=0
    iteration_newton=0
    f_a=func(y_sample1, a)
    f_b=func(y_sample1, b)
    if verbose==True:
        
        print(f"at {a} f(a)={f_a}")
        print(f"at {b} f(b)={f_b}")

    first_der=derivative(y_sample1)
    second_der=derivative(first_der)
    i=random.uniform(a, b)
    i_der1=func(first_der, i)
   
    i_der2=func(second_der, i)
    if verbose==True:
        print(f"y'={i_der1}")
        print(f"y''={i_der2}")
    if (i_der1>0 and i_der2>0) or (i_der1<0 and i_der2<0):
        X.append(b-(func(y_sample1, b))/func(first_der, b))
    elif (i_der1>0 and i_der2<0) or (i_der1<0 and i_der2>0):
        X.append(a-(func(y_sample1, a))/func(first_der, a))
    while True:
        X_current=X[j]
        f_val=func(y_sample1, X_current)
        f_der_val=func(first_der, X_current)
        x_next=X_current-f_val/f_der_val
        X.append(x_next)
        iteration_newton+=1
        if verbose==True:
            print(f"Iteration {j+1}: x={x_next} f(x)={func(y_sample1, x_next)}")
        if abs(X[j+1] - X[j]) <= delta:
            return round(X[-1], 4), func(y_sample1, round(X[-1], 4)), iteration_newton
        
        j += 1



def lari_method(y_sample2, a, b, delta=0.01, verbose=True):
    X=[]
    j=0
    iteration_secant=0
    f_a=func(y_sample2, a)
    f_b=func(y_sample2, b)
    if verbose==True:
        
        print(f"at {a} f(a)={f_a}")
        print(f"at {b} f(b)={f_b}")
    
    first_der=derivative(y_sample2)
    second_der=derivative(first_der)
    i=random.uniform(a, b)
    i_der1=func(first_der, i)
    i_der2=func(second_der, i)
    if verbose==True:
        print(f"y'={i_der1}")
        print(f"y''={i_der2}")
    if (i_der1>0 and i_der2>0) or (i_der1>0 and i_der2<0):
        X.append(a-(func(y_sample2, a)*(b-a)/(func(y_sample2,b)-func(y_sample2, a))))
        group=1
    elif (i_der1<0 and i_der2>0) or (i_der1<0 and i_der2<0):
        X.append(b-(func(y_sample2, b)*(a-b)/(func(y_sample2, a)-func(y_sample2, b))))
        group=2
    while True:
        X_current=X[j]
        f_val=func(y_sample2, X_current)
        
        if group==1:
            x_next=X_current-(func(y_sample2, X_current)*(a-X_current)/(func(y_sample2, a)-func(y_sample2, X_current)))
        else:
            x_next=b-(func(y_sample2, b)*(X_current-b)/(func(y_sample2, X_current)-func(y_sample2, b)))
        X.append(x_next)
        iteration_secant+=1
        if verbose==True:
            print(f"Iteration {j+1}: x={x_next} f(x)={func(y_sample2, x_next)}")
        if abs(X[j+1] - X[j]) <= delta:
            return round(X[-1], 4), func(y_sample2, round(X[-1], 4)), iteration_secant
        
        j += 1

def kiselu_method(y_sample3, a, b, delta=0.01, verbose=True):
    X=[]
    j=0
    iteration_bisect=0
    f_a=func(y_sample3, a)
    f_b=func(y_sample3, b)
    if verbose==True:
        print(f"at {a} f(a)={f_a}")    
        print(f"at {b} f(b)={f_b}")
    if f_a<=0:
        a_sign=0
    else:
        a_sign=1
    if f_b<=0:
        b_sign=0
    else:
        b_sign=1
    X.append((a+b)/2)
    while True:
        X_current=X[j]
        f_val=func(y_sample3, X_current)
        if f_val<=0:
            f_sign=0
        else:
            f_sign=1
        if f_sign==a_sign:
            a=X_current
        else:
            b=X_current
        
        x_next=(a+b)/2
        X.append(x_next)
        iteration_bisect+=1
        
        if verbose==True:
            print(f"Iteration {j+1}: [{a, b}] x={x_next} f(x)={func(y_sample3, x_next)}")
        if abs(X[j+1] - X[j]) <= delta:
            return round(X[-1], 4), func(y_sample3,  round(X[-1], 4)), iteration_bisect
        
        j += 1










   


