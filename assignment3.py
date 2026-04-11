def cny_to_jpy(amount):
    jpy = amount * 20
    print(f"{amount}人民币转换成日元为：{jpy:.1f}日元")
    return jpy

def cny_to_usd(amount):
    usd = amount * 0.14
    print(f"{amount}人民币转换成美元为：{usd:.2f}美元")
    return usd

def jpy_to_cny(amount):
    cny = amount / 20
    print(f"{amount}日元转换成人民币为：{cny:.2f}人民币")
    return cny

def usd_to_cny(amount):
    cny = amount / 0.14
    print(f"{amount}美元转换成人民币为：{cny:.2f}人民币")
    return cny


def exchange(amount, method):
    if method == 'cny2jpy':
        return cny_to_jpy(amount)
    elif method == 'cny2usd':
        return cny_to_usd(amount)
    elif method == 'jpy2cny':
        return jpy_to_cny(amount)
    elif method == 'usd2cny':
        return usd_to_cny(amount)
    elif method == 'usd2jpy':
        usd2c = usd_to_cny(amount)
        c2j = cny_to_jpy(usd2c)
        return c2j
    else:
        print("不支持的兑换方式")
        return None


print("===== 题目要求计算 =====")
exchange(100, 'cny2usd')    # 100人民币→美元
exchange(100, 'cny2jpy')    # 100人民币→日元
exchange(100, 'usd2cny')    # 100美元→人民币
exchange(100, 'usd2jpy')    # 100美元→日元


test_cases = [
    # (金额, 方法, 预期结果, 用例说明)
    (100, 'cny2jpy', 2000.0, "100人民币转日元"),
    (100, 'cny2usd', 14.0, "100人民币转美元"),
    (2000, 'jpy2cny', 100.0, "2000日元转人民币"),
    (14, 'usd2cny', 100.0, "14美元转人民币"),
    (100, 'usd2jpy', 14285.7, "100美元转日元（保留1位）"),
    (0, 'cny2jpy', 0.0, "0元转日元"),
    (1, 'cny2usd', 0.14, "1人民币转美元"),
]


def test_exchange():
    print("\n===== 开始测试 =====")
    pass_count = 0
    fail_count = 0

    for amount, method, expect, desc in test_cases:
        real = exchange(amount, method)

        if abs(real - expect) < 0.1:
            print(f"【通过】{desc}")
            pass_count += 1
        else:
            print(f"【失败】{desc}，预期：{expect}，实际：{real:.1f}")
            fail_count += 1

    print("\n===== 测试结果汇总 =====")
    print(f"通过：{pass_count} 条")
    print(f"失败：{fail_count} 条")

test_exchange()
