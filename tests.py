from LogTable import LogTable
from utils import avgs
from data import get_logs

# LogTable tests

lt = LogTable(["tests.log"], get_logs, response_time=("response_time", sum, avgs),
                                        timestamp=("@timestamp",),
                                        status=("status",),
                                        order_by="url")


def test_state():
    assert ["response_time", "@timestamp", "status", "url"] == lt.fields_names
    assert lt.logs == get_logs


def test_result():
    dt, dt_counts = lt.get_data()
    assert dt_counts["/api/context/..."] == 1 and dt_counts["/api/homeworks/..."] == 8
    assert dt == {'/api/homeworks/...': [0.173, '2025-06-28T06:37:57+00:00', 200], 
                '/api/context/...': [0.032, '2025-06-28T06:37:57+00:00', 200, '/api/context/...']}
    assert len(lt.get_table()) == 2

# data tests


def test_get_logs():
    for i in get_logs("none", []):
        assert isinstance(i, FileNotFoundError)
