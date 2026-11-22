def money_change(money):
    assert 0 <= money <= 10 ** 3
    tens = money // 10
    remainder = money % 10
    fives = remainder // 5
    ones = remainder % 5
    return tens + fives + ones


if __name__ == '__main__':
    input_money = int(input())
    print(money_change(input_money))
