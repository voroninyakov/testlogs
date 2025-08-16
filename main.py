import argparse
from utils import avgs
from LogTable import LogTable
from data import get_logs


def start():
    parser = argparse.ArgumentParser()
    parser.add_argument('--file', nargs="+")
    parser.add_argument('--report')
    args = parser.parse_args()
    log_table = LogTable(args.file, get_logs, response_time=("response_time", sum, avgs))
    if args.report:
        print(args.report)
    print(log_table)


if __name__ == "__main__":
    start()
