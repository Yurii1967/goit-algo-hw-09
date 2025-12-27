# Homework 9
from time import perf_counter
from typing import Dict, List

COINS: List[int] = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int, coins: List[int] = COINS) -> Dict[int, int]:
    """
    Жадібний алгоритм видачі решти
    """
    if amount < 0:
        raise ValueError("Сума повинна бути невідʼємною")

    result: Dict[int, int] = {}

    for coin in sorted(coins, reverse=True):
        count, amount = divmod(amount, coin)
        if count > 0:
            result[coin] = count

    return result


def find_min_coins(amount: int, coins: List[int] = COINS) -> Dict[int, int]:
    """
    Динамічне програмування — мінімальна кількість монет
    """
    if amount < 0:
        raise ValueError("Сума повинна бути невідʼємною")

    dp = [float("inf")] * (amount + 1)
    prev = [-1] * (amount + 1)

    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                prev[i] = coin

    result: Dict[int, int] = {}
    current = amount

    while current > 0:
        coin = prev[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin

    return dict(sorted(result.items()))


def benchmark(amount: int) -> None:
    start = perf_counter()
    greedy = find_coins_greedy(amount)
    greedy_time = perf_counter() - start

    start = perf_counter()
    dp = find_min_coins(amount)
    dp_time = perf_counter() - start

    print(f"\nСума: {amount}")
    print(f"Greedy result: {greedy}, time: {greedy_time:.6f}s")
    print(f"DP result    : {dp}, time: {dp_time:.6f}s")


if __name__ == "__main__":
    test_amounts = [113, 999, 10_000]

    for amount in test_amounts:
        benchmark(amount)
