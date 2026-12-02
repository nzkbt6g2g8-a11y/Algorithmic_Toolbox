def change_naive(money):
    min_coins = float("inf")

    for num1 in range(money + 1):
        for num3 in range(money // 3 + 1):
            for num4 in range(money // 4 + 1):
                if 1 * num1 + 3 * num3 + 4 * num4 == money:
                    min_coins = min(min_coins, num1 + num3 + num4)

    return min_coins


def change(money):
    t = [0] * (money + 1)
    coins = [1, 3, 4]

    for i in range(1, money + 1):
        t[i] = t[i - 1] + 1
        for c in coins[1:]:
            if i >= c:
                t[i] = min(t[i], t[i - c] + 1)

    return t[money]


if __name__ == '__main__':
    amount = int(input())
    print(change(amount))
