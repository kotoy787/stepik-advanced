#
def matrix(n=1, m=None, value=0):
    # Если ширина не указана, считаем, что матрица квадратная
    if m is None:
        m = n
    
    # Создаем матрицу размером n строк на m столбцов
    # range(m) создает m элементов в строке
    res = [[value] * m for _ in range(n)]
    
    return res
