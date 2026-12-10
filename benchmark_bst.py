"""Compare an unsorted Python list with the project BST; Python 3 standard library only."""
import csv
import platform
import random
import statistics
from pathlib import Path
from time import perf_counter_ns
from operator import itemgetter
from bst_progress import BSTProgress

SIZES = (100, 1000, 10000)
TRIALS = 30
BATCH = 100
PAGE_MAX = 500
SEED = 42

class ArrayProgress:
    def __init__(self, rows):
        self.rows = list(rows)

    def search(self, page):
        return [name for name, p in self.rows if p == page] or None

    def ordered(self):
        return sorted(self.rows, key=itemgetter(1))

    def update(self, name, old, new):
        for i, row in enumerate(self.rows):
            if row == (name, old):
                self.rows[i] = (name, new)
                return True
        return False


def elapsed(fn, count=1):
    start = perf_counter_ns()
    result = fn()
    return (perf_counter_ns() - start) / 1e6 / count, result


def benchmark():
    results = []
    rng = random.Random(SEED)
    for n in SIZES:
        times = { (kind, op): [] for kind in ('Array', 'BST')
                  for op in ('sort', 'search', 'update') }
        for trial in range(TRIALS):
            rows = [(f'M{i:05d}', rng.randint(0, PAGE_MAX)) for i in range(n)]
            queries = [rng.randint(0, PAGE_MAX) for _ in range(BATCH)]
            updates = [(rows[i][0], rows[i][1], (rows[i][1] + rng.randint(1, PAGE_MAX)) % (PAGE_MAX+1))
                       for i in rng.sample(range(n), BATCH)]
            array = ArrayProgress(rows)
            bst = BSTProgress()
            for name, page in rows:
                bst.insert(page, name)
            implementations = [('Array', array.ordered, array.search, array.update),
                               ('BST', lambda: bst.range_search(0, None), bst.search, bst.update)]
            if trial % 2:
                implementations.reverse()
            outputs = {}
            for kind, order, search, update in implementations:
                t, ordered = elapsed(order)
                times[kind, 'sort'].append(t)
                t, found = elapsed(lambda: [search(q) for q in queries], BATCH)
                times[kind, 'search'].append(t)
                t, updated = elapsed(lambda: [update(*u) for u in updates], BATCH)
                times[kind, 'update'].append(t)
                outputs[kind] = (ordered, found, updated, order())
            a, b = outputs['Array'], outputs['BST']
            # Order within the same page is irrelevant; verify all records and page ordering.
            assert a[0] == b[0]
            assert a[1] == b[1]
            assert all(a[2]) and all(b[2])
            assert sorted(a[3]) == sorted(b[3])
            assert [p for _, p in b[3]] == sorted(p for _, p in b[3])
        for op in ('sort', 'search', 'update'):
            for kind in ('Array', 'BST'):
                vals = times[kind, op]
                results.append((n, op, kind, statistics.mean(vals), statistics.stdev(vals)))
    return results


if __name__ == '__main__':
    print(platform.platform(), platform.python_version())
    rows = benchmark()
    output = Path(__file__).with_name('benchmark_results.csv')
    with output.open('w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['members', 'operation', 'structure', 'mean_ms', 'stdev_ms'])
        writer.writerows(rows)
    for n, op, kind, mean, sd in rows:
        print(f'{n:5} {op:7} {kind:5} {mean:.6f} ms (SD {sd:.6f})')
    print('Saved:', output)
