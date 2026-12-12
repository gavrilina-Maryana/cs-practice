import numpy as np

def make_hours():
    return np.arange(0, 22, 3).tolist()

def vector_report(values):
    arr = np.array(values)
    return {
        "third": float(arr[2]),
        "last": float(arr[-1]),
        "middle": arr[2:6].tolist(),
        "every_second": arr[::2].tolist(),
        "reversed": arr[::-1].tolist()
    }

def change_vector(values):
    arr = np.array(values, dtype=float).copy()
    arr[2:4] = 99
    arr[::2] = -1
    return arr.tolist()

def cap_above(values, limit):
    arr = np.array(values, dtype=float).copy()
    arr[arr > limit] = limit
    return arr.tolist()

def celsius_to_fahrenheit(values):
    arr = np.array(values, dtype=float)
    return (arr * 9 / 5 + 32).tolist()

if __name__ == "__main__":
    test_vector = [0, 3, 6, 9, 12, 15, 18, 21]
    print(make_hours())
    print(vector_report(test_vector))
    print(change_vector(test_vector))
    print(cap_above(test_vector, 10))
    print(celsius_to_fahrenheit(test_vector))