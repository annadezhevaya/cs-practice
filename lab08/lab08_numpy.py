import numpy as np

# ---------------------------------------------------------------
# Задание 1. Создание векторов и матриц
# ---------------------------------------------------------------
hours = np.arange(0, 22, 3)                 
line = np.linspace(0, 1, 5)                 
zeros = np.zeros(6, dtype=int)             
unknown_table = np.full((2, 3), -1)         
identity = np.eye(3, dtype=int)             

print("Задание 1")
print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)
print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)

# ---------------------------------------------------------------
# Задание 2. Индексы и срезы в векторе
# ---------------------------------------------------------------
print("\nЗадание 2")
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2-5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("В обратном порядке:", hours[::-1])

# ---------------------------------------------------------------
# Задание 3. Строки и столбцы таблицы
# ---------------------------------------------------------------
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("\nЗадание 3")
print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
center = temperatures[0:2, 1:3]
print("Центральный фрагмент 2x2:\n", center)
print("Форма фрагмента:", center.shape)

# ---------------------------------------------------------------
# Задание 4. Прямоугольные срезы
# ---------------------------------------------------------------
matrix = np.arange(1, 26).reshape(5, 5)

print("\nЗадание 4")
print("matrix:\n", matrix)

first_rows = matrix[:3]
print("Первые три строки:\n", first_rows)
print("shape:", first_rows.shape)

last_rows = matrix[-2:]
print("Последние две строки:\n", last_rows)
print("shape:", last_rows.shape)

first_cols = matrix[:, :2]
print("Первые два столбца:\n", first_cols)
print("shape:", first_cols.shape)

fragment = matrix[1:4, 2:5]
print("Строки 1-3, столбцы 2-4:\n", fragment)
print("shape:", fragment.shape)

corner = matrix[-2:, -2:]
print("Угловой блок 2x2 справа внизу:\n", corner)
print("shape:", corner.shape)

# ---------------------------------------------------------------
# Задание 5. Изменение массива с помощью срезов
# ---------------------------------------------------------------
print("\nЗадание 5")

# Примеры из условия
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
print("vector после vector[1:4] = 0:", vector)

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9
print("small_matrix:\n", small_matrix)

# Изменение вектора
changed_hours = hours.copy()
changed_hours[2:5] = 99     
changed_hours[::2] = -1      
print("changed_hours:", changed_hours)
print("hours (исходный):", hours)
# .copy() нужен потому, что обычный срез и присваивание вида b = a дают не
# новый массив, а представление (view) на те же данные. Без копии изменения
# changed_hours изменили бы и исходный hours. copy() создаёт независимый
# массив с отдельной памятью.

# Изменение матрицы
changed_matrix = matrix.copy()
changed_matrix[1, :] = 0            
changed_matrix[:, -1] = -1           
changed_matrix[1:4, 1:4] = 100       
print("changed_matrix:\n", changed_matrix)
print("matrix (исходная):\n", matrix)

# ---------------------------------------------------------------
# Задание 6. Изменение формы
# ---------------------------------------------------------------
numbers = np.arange(12)             
table = numbers.reshape(3, 4)
transposed = table.T

print("\nЗадание 6")
print("numbers.shape:", numbers.shape)
print("table.shape:", table.shape)
print("transposed.shape:", transposed.shape)
# reshape(3, 4) работает, потому что 3 * 4 = 12 равно числу элементов в numbers.
# reshape(5, 3) вызовет ошибку, потому что 5 * 3 = 15 не равно 12:
# из 12 элементов нельзя собрать массив из 15 ячеек.
