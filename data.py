import json


def get_logs(filename, *fields):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f.readlines():
                data = json.loads(line)
                yield list(map(data.get, fields))
    except FileNotFoundError as e:
        yield e
