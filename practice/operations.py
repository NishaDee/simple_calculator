'''This module provides basic arithmetic operations'''


def add(a: float, b: float) -> float:
    '''return the sum of a and b'''
    return a + b

def subtract(a: float, b: float) -> float:
    '''return the difference of a and b'''
    return a - b

def multiply(a: float, b: float) -> float:
    '''return the product of a and b'''
    return a * b

def divide(a: float, b: float) -> float:
    '''return the quotient of a and b'''
    if b == 0:
        raise ValueError ('cannot divide by zero')
    return a/b