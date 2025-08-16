from tabulate import tabulate
from data import get_logs


class LogTable:
    """
    Табличное представление из логов
    """
    def __init__(self, files: list[str], get_logs_func, order_by="url", **fields):
        """
        При формировании полей в выборке из логов, используется следующая конструкция,
        на примере response_time:
        LogTable(..., response_time=("response_time", sum, avgs), ...)
        
        response_time - имя для отчета
        response_time - (тоже самое) имя в логах
        sum - ф-я которая сложит все значения которые мы передадим, старое для сортировки по другому полю,
                и попавшееся в новой строке с таким же сортировочным полем
        avgs - ф-я которая должна принимать на вызов значение, количества по сортировке элементов,
                а также ключ в таблице отчете и саму таблицу, функция работает со значением как раз
                перед формированием отчета
        
        Но мы также можем добавить параметр и без обработок:

        LogTable(..., timestamp=("@timestamp",), ...)

        """
        self.files = files
        self.fields = fields
        self.fields_names = []
        for _, v in self.fields.items():
            self.fields_names.append(v[0])
        self.fields_names.append(order_by)
        self.order_by = order_by
        self.order_index = list(self.fields_names).index(order_by)
        self.logs = get_logs_func

    def __repr__(self):
        return tabulate(self.get_table(),
                        headers=['total', self.order_by] + list(self.fields))

    def get_data(self):
        """
        Взятие данных из логов, преобразование и сортировка по полю order_by
        """
        dt = {}
        dt_counts = {}
        for file in self.files:
            for line in self.logs(file, *list(self.fields_names)):
                if line[self.order_index] not in dt:
                    dt[line[self.order_index]] = line
                    dt_counts[line[self.order_index]] = 1
                else:
                    old_line = dt[line[self.order_index]]
                    new_line = []
                    for i in range(len(line)-1):
                        if len(self.fields[list(self.fields)[i]]) > 1:
                            func = self.fields[list(self.fields)[i]][1]
                            new_line.append(func([line[i], old_line[i]]))
                        else:
                            new_line.append(line[i])
                    dt_counts[line[self.order_index]] += 1
                    dt[line[self.order_index]] = new_line
        for k, j in dt.items():
            for f in j:
                if dt_counts[k] > 1 and len(self.fields[list(self.fields)[j.index(f)]]) > 2:
                    func = self.fields[list(self.fields)[j.index(f)]][2]
                    j[j.index(f)] = func(j[j.index(f)], dt_counts, dt, k)
        return dt, dt_counts

    def get_table(self):
        """
        Формирование двухмернного массива
        """
        c = 0
        table = []
        data = self.get_data()
        for k, v in data[0].items():
            table.append([c, data[1][k], k, *v])
            c += 1
        return table
