import numpy as np
from pprint import pprint

def make_hours():
    return np.array([0.0, 3.0, 6.0, 9.0, 12.0, 15.0, 18.0, 21.0])

def vector_report(values):
    return {
        "third": values[2],
        "last": values[-1],
        "middle": values[2:6].tolist(),
        "every_second": values[::2].tolist(),
        "reversed": values[::-1].tolist()
    }

def change_vector(values):
    val_copy = values.copy()
    val_copy[2:4] = 99
    val_copy[::2] = -1
    return val_copy

def cap_above(values, limit):
    val_lim = values.copy()
    val_lim[val_lim > limit] = limit
    return val_lim

def celsius_to_fahrenheit(values):
    fahrenheit = values * 9 / 5 + 32
    return fahrenheit
    
vector = make_hours()
vector_new = change_vector(vector)
vector_lim = cap_above(vector)
vector_fah = celsius_to_fahrenheit(vector)

pprint(vector_report(vector))
print(vector)
print(vector_new)
print(vector_lim)
print(vector_fah)