"""Plan one read-only review window. The host assesses evidence after pagination."""
import argparse
import json
from datetime import date, timedelta


def next_window(end, current, decision):
    if decision != 'insufficient' or current not in ('start', '180', '365'):
        return None
    days = {'start': 180, '180': 365, '365': None}[current]
    start = end - timedelta(days=days - 1) if days else date.min
    return {'fromDate': start.isoformat(), 'throughDate': end.isoformat()}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('through', type=date.fromisoformat)
    parser.add_argument('current', choices=['start', '180', '365', 'all', 'explicit'])
    parser.add_argument('decision', choices=['insufficient', 'sufficient', 'incomplete'])
    args = parser.parse_args()
    print(json.dumps(next_window(args.through, args.current, args.decision)))
