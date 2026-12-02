"""运行：python judge.py reference；或将 reference 换成 v0、v1 等。"""
from functools import lru_cache
import importlib.util
from pathlib import Path
import random
import subprocess
import sys
import time


def encode(weights, limit):
    return f"{len(weights)} {limit}\n" + " ".join(map(str, weights)) + "\n"


def exhaustive_answer(weights, limit):
    # 枚举第一个孩子独坐或与任意合适的孩子合坐，取得真正的最小值。
    @lru_cache(None)
    def search(remaining):
        if not remaining:
            return 0
        best = 1 + search(remaining[1:])
        for j in range(1, len(remaining)):
            if remaining[0] + remaining[j] <= limit:
                best = min(best, 1 + search(remaining[1:j] + remaining[j + 1:]))
        return best
    return search(tuple(weights))


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else 'reference'
    path = Path(__file__).resolve().parent / folder / 'solution.py'
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location('candidate', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    cases = [
        ('official_sample', [7, 2, 3, 9], 10, 3),
        ('single', [5], 10, 1),
        ('exact_limit', [4, 6], 10, 1),
        ('over_limit', [5, 6], 10, 2),
        ('odd_count', [2, 2, 2, 2, 2], 10, 3),
        ('all_single', [6, 7, 8, 9], 10, 4),
        ('pairing_choice', [1, 2, 8, 9], 10, 2),
        ('equal_weights', [5, 5, 5, 5], 10, 2),
        ('unit_capacity', [1, 1, 1], 1, 3),
        ('large_numbers', [10**9, 1, 999999999], 10**9, 2),
    ]
    rng = random.Random(1090)
    for i in range(100):
        limit = rng.randint(1, 30)
        weights = [rng.randint(1, limit) for _ in range(rng.randint(1, 10))]
        cases.append((f'random_{i}', weights, limit, exhaustive_answer(weights, limit)))
    passed = 0
    for name, weights, limit, expected in cases:
        try:
            result = module.solve(encode(weights, limit))
            assert isinstance(result, str), 'solve must return str'
            assert result.split() == [str(expected)], f'expected {expected}, got {result!r}'
            passed += 1
        except Exception as exc:
            print(f'FAIL {name}: {exc}; weights={weights}, limit={limit}')
    print(f'Functional tests: {passed}/{len(cases)}')
    cli = subprocess.run([sys.executable, str(path)], input=encode([7,2,3,9],10),
                         capture_output=True, text=True, timeout=10)
    cli_ok = cli.returncode == 0 and cli.stdout.split() == ['3']
    print(f'CLI test: {"PASS" if cli_ok else "FAIL"}')
    if not cli_ok:
        print(cli.stderr)
    started = time.perf_counter()
    try:
        result = subprocess.run([sys.executable, str(path)],
                 input=encode([6,4] * 100000, 10), capture_output=True, text=True, timeout=15)
        large_ok = result.returncode == 0 and result.stdout.split() == ['100000']
        print(f'Large test: {"PASS" if large_ok else "FAIL"}, {time.perf_counter()-started:.3f}s')
    except subprocess.TimeoutExpired:
        large_ok = False
        print('Large test: TIMEOUT (15s)')
    return 0 if passed == len(cases) and cli_ok and large_ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
