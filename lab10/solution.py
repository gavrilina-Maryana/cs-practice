import numpy as np

def make_table(rows, columns):
    arr = np.arange(rows * columns).reshape(rows, columns)
    return arr.tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    arr = np.array(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    arr = np.array(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()

def matrix_vector_product(matrix, vector):
    arr_m = np.array(matrix)
    arr_v = np.array(vector)
    return (arr_m @ arr_v).tolist()

def matrix_multiply(left, right):
    arr_l = np.array(left)
    arr_r = np.array(right)
    return (arr_l @ arr_r).tolist()

def transpose_matrix(matrix):
    arr = np.array(matrix)
    return arr.T.tolist()

def solve_system(matrix, vector):
    arr_m = np.array(matrix)
    arr_v = np.array(vector)
    res = np.linalg.solve(arr_m, arr_v)
    return np.round(res, 6).tolist()

def tensor_channel_mean(tensor):
    arr = np.array(tensor)
    return np.round(np.mean(arr, axis=-1), 6).tolist()

def point_distance(first, second):
    arr_1 = np.array(first)
    arr_2 = np.array(second)
    dist = np.linalg.norm(arr_1 - arr_2)
    return round(float(dist), 6)
