import numpy as np
from pprint import pprint

def make_hours():
    return np.arange(0.0, 22.0, 3)

def vector_report(values):
    return {
        "third" : values[2].tolist(),
        "last" : values[-1].tolist(),
        "midlle" : values[2:6].tolist(),
        "every_second" : values[::2].tolist(),
        "reversed" : values[::-1].tolist()
    }

def change_vector(values):
    val_copy = values.copy()
    #val_copy = values
    val_copy[2:4] = 99
    val_copy[::2] = -1
    return val_copy

def cap_above(values, limit):
    arr = values.copy()
    arr[arr > limit] = limit
    return arr

def celsius_to_fahrenheit(values):
    return values * (9/5 + 32)

vector = make_hours()
vector_new = change_vector(vector)
pprint(make_hours())
print(vector_report(vector))
pprint(celsius_to_fahrenheit(vector))
print(cap_above(vector, limit))
print(vector)
print(vector)