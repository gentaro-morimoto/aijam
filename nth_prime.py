#!/usr/bin/env python3
"""
Nth Prime Number
N番目の素数を求めるプログラム
"""

import sys
import math
from typing import List


def is_prime(n: int) -> bool:
    """
    素数判定

    Args:
        n: 判定する整数

    Returns:
        素数ならTrue、そうでなければFalse
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    # 3から√nまでの奇数で割り切れるか確認
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def nth_prime(n: int) -> int:
    """
    N番目の素数を求める

    Args:
        n: 何番目の素数を求めるか（1以上の整数）

    Returns:
        N番目の素数

    Raises:
        ValueError: nが1未満の場合
    """
    if n < 1:
        raise ValueError("nは1以上の整数を指定してください。")

    count = 0
    candidate = 1

    while count < n:
        candidate += 1
        if is_prime(candidate):
            count += 1

    return candidate


def first_n_primes(n: int) -> List[int]:
    """
    最初のN個の素数を求める

    Args:
        n: 素数の個数

    Returns:
        最初のN個の素数のリスト
    """
    primes = []
    candidate = 1

    while len(primes) < n:
        candidate += 1
        if is_prime(candidate):
            primes.append(candidate)

    return primes


def main():
    """メイン関数"""
    if len(sys.argv) < 2:
        print("使用方法: python nth_prime.py <N>")
        print("N番目の素数を求めます。")
        print()
        print("例: python nth_prime.py 10")
        print("    → 10番目の素数（29）を出力")
        sys.exit(1)

    try:
        n = int(sys.argv[1])
    except ValueError:
        print("エラー: Nは整数で指定してください。")
        sys.exit(1)

    if n < 1:
        print("エラー: Nは1以上の整数を指定してください。")
        sys.exit(1)

    # N番目の素数を計算
    result = nth_prime(n)

    print(f"{n}番目の素数: {result}")

    # 最初のN個の素数も表示（Nが小さい場合）
    if n <= 20:
        primes = first_n_primes(n)
        print(f"最初の{n}個の素数: {primes}")


if __name__ == "__main__":
    main()
