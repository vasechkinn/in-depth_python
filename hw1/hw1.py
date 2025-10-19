from typing import Callable, Any

def map(arr, func):
    """
    Применяет к каждому элементу списка elements функцию func,
    возвращая новый список (не изменяет переданный!).
    """
    res = []

    for elem in arr:
        res.append(func(elem))

    return res

def filter(arr, func):
    """
    Выполняет фильтрацию элементов: каждый элемент из списка elements,
    который удовлетворяет предикату predicate (функция, которая возвращает True/False),
    добавляется в новый список-результат.
    """
    res = []

    for elem in arr:
        if func(elem):
            res.append(elem)

    return res

def reduse(arr, func, start_val = None):
    """
    Выполняет "сворачивание" списка elements в одно значение.
    Принцип работы:
    1) Если список elements пустой, вернуть start_value
    2) Если start_value это None, считать что start_value это elements[0] (при этом
        не забыть "убрать" первый элемент, чтобы он не использовался дважды)
    3) Для каждого элемента из списка и аккумулятора (аккумулятор накапливает значения)
        вызвать фунцию func, которая принимает два параметра и возвращает один результат.
    """

    if len(arr) == 0:
        return start_val
    
    if start_val is None:
        start_val = arr[0]
        arr = arr[1:]

    acc = start_val
    for elem in arr:
        acc = func(acc, elem)

    return acc

# def map_every(elems, func: Callable[..., Any], n: int):
#     """
#     Применяет функцию func к каждому n-ому элементу списка elements 
#     (индексация с 0 — считать, что «каждый n-ый» означает элементы с
#     индексами 0, n, 2n, ...)
#     test: [1,2,3,4,5,6], lambda x: x*10, 2 -> [10, 2, 30, 4, 50, 6]
#     """
#     res = elems.copy()
#     if not isinstance(n, int):  raise TypeError('ne int')

#     if len(elems) == 0 or len(elems) <= n:
#         return None
    
#     for i in range(0, len(elems), n):
#         res[i] = func(elems[i])

#     return res

# print(map_every([1,2,3,4,5,6], lambda x: x*10, 5))

# def sum_by(arr, func: Callable[..., Any]):
#     """
#     sum_by — суммирует элементы списка numbers , предварительно 
#     применив к каждому элементу функцию func . На базе sum_by реализуйте
#     vector_length(x, y, z) — вычисление длины 
#     вектора в трёхмерном пространстве: sqrt(x^2 + y^2 + z^2)
#     """
#     res = map(arr, func)
#     return reduse(res, lambda a, b: a + b)

# def vector_length(x, y, z):
#     """
#     vector_length(x, y, z) — вычисление длины 
#     вектора в трёхмерном пространстве: sqrt(x^2 + y^2 + z^2)
#     """
#     arr = [x, y, z]
#     result = sum_by(arr, lambda x: x*2) ** 0.5
#     return round(result, 0)

# print(vector_length(1,2,2))

# def take_while(elems, func: Callable[..., Any]):
#     """
#     Берёт элементы из начала списка elements , 
#     пока предикат func возвращает True
#     """
#     res = []
    
#     for elem in elems:
#         if not func(elem):
#             return res
#         res.append(elem)
        
#     return res

# print(take_while([2,4,6,7,8], lambda x: x%2==0))

# **********************************************************************
# def count_calls(func):
#     count = 0

#     def wrapper(*args, **kwargs):
#         nonlocal count
#         count += 1

#         print(f'функция была вызвана {count} раз')
        
#         return func(*args, **kwargs)
    
#     return wrapper

# @count_calls
# def greet(name):
#     print(f"Привет, {name}!")

# greet('1')
# greet('2')

# def type_check(types):
#     """
#     Создать декоратор type_check , принимающий ожидаемые 
#     типы аргументов в виде кортежа (или позиционных параметров). 
#     Декоратор проверяет типы всех позиционных аргументов функции
#     """
#     def function(func):
        
#         def wrapper(*args):
#             if len(args) != len(types):
#                 raise ValueError('длины массивов не совпадают')
            
#             for i in range(len(args)):
#                 if not isinstance(args[i], types[i]):
#                     raise TypeError(f'ожидалось {types[i]}, получено {type(args[i])} ')

#             return func(*args) # тут передаются значения в изначальную функцию с новыми фичами
#         return wrapper
#     return function

# @type_check((int, int))
# def add(a, b):
#     return a + b

# print(add(2, '3'))

def validate_range(min_value, max_value):
    """
    Создать декоратор validate_range , который 
    проверяет, что все числовые аргументы функции ( int или float ) 
    находятся в заданном диапазоне [min_value, max_value] . 
    Если какой-либо аргумент выходит за пределы, выбрасывать ValueError
    """
    def function(func: Callable[..., Any]):

        def wrapper(value: int | float):
            if value > max_value or value < min_value:
                raise ValueError(f"{value} не входит в диапазон от {min_value} до {max_value}")

            return func(value)
        return wrapper
    return function

@validate_range(0, 100)
def set_percentage(value):
    print(f"Установлено значение: {value}%")

set_percentage(150)