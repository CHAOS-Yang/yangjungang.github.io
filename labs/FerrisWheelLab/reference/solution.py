"""CSES 1090 Ferris Wheel：排序后，从最轻和最重两端安排。"""
import sys


def parse_input(text):
    values = list(map(int, text.split()))
    n, limit = values[:2]
    return values[2:2 + n], limit


def minimum_gondolas(weights, limit):
    ordered = sorted(weights)
    left = 0
    right = len(ordered) - 1
    cabins = 0
    while left <= right:
        # 最重的孩子本轮一定上车；能带上最轻的孩子就一起安排。
        if left < right and ordered[left] + ordered[right] <= limit:
            left += 1
        right -= 1
        cabins += 1
    return cabins


def solve(text):
    weights, limit = parse_input(text)
    return str(minimum_gondolas(weights, limit)) + "\n"


if __name__ == '__main__':
    sys.stdout.write(solve(sys.stdin.read()))
