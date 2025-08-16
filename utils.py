# Функции для обработки данных из логов

def avgs(value, counts, dt, key):
    return round(value / counts[list(counts)[list(dt.keys()).index(key)]], 3)
