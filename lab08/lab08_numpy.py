import numpy as np

def reshape_rows(values, width):
    values = np.asarray(values, dtype = float)
    padding = width - (values.size % width)
    if padding < width:
        values = np.append(values, [0.0]*padding)
    values = values.reshape(-1, width)
    return values

def block(matrix, rows, columns):
    matrix = np.asarray(matrix, dtype = float)
    res = matrix[np.ix_(rows, columns)]
    return res

def column_means(matrix):
    matrix = np.asarray(matrix, dtype = float)
    return np.mean(matrix, axis = 0)

def get_rect_slices(matrix):
    res = {}
    res['first_3_rows'] = matrix[:3, :]
    res['last_2_cols'] = matrix[:, -2:]
    res['frag_1_3_2_4'] = matrix[1:4, 2:5]
    res['corner_2x2'] = matrix[-2:, -2:]
    return res

matrix_4 = np.arange(1, 26).reshape(5, 5)
result_4 = get_rect_slices(matrix_4)
print("\n--- Задание 4 ---")
for name, arr in result_4.items():
    print(f"{name}:\n{arr}\nshape: {arr.shape}")

def change_hours(hours):
    changed = hours.copy()
    changed[2:5] = 99
    changed[1::2] = -1
    return changed

def change_matrix(matrix):
    changed = matrix.copy()
    changed[1, :] = 0
    changed[:, -1] = -1
    changed[0:3, 0:3] = 100
    return changed

hours_for_change = np.arange(0, 21, 3)
print("Исходный hours:", hours_for_change)
print("Измененный hours:", change_hours(hours_for_change))

matrix_5 = np.arange(1, 26).reshape(5, 5)
print("Исходная matrix:\n", matrix_5)
print("Измененная matrix:\n", change_matrix(matrix_5))


def reshape_and_transpose(numbers):
    table = numbers.reshape(3, 4)
    transposed = table.T
    return table, transposed

numbers = np.arange(12)
table_6, transposed_6 = reshape_and_transpose(numbers)
print("Форма numbers:", numbers.shape)
print("Форма table:", table_6.shape)
print("Форма transposed:", transposed_6.shape)