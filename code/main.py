import math


def f(x):
    return (2 * x + 1) * (3 * x + 2) * math.cbrt(3 * x + 2)


# 1. Алгоритм Свенна
def svenn(x0, delta):
    nf = 0

    def eval_f(val):
        nonlocal nf
        nf += 1
        return f(val)

    print("Алгоритм Свенна")
    print(f"{'k':<5} | {'Delta':<8} | {'x_k':<10} | {'f(x_k)':<12} | {'f_new < f_old':<15}")
    print("-" * 65)

    x = [x0]
    f_val = [eval_f(x0)]
    k = 0
    p = 0

    print(f"{k:<5} | {delta:<8} | {x[0]:<10.4f} | {f_val[0]:<12.6f} | {'-':<15}")

    current_delta = delta
    x.append(x[0] + current_delta)
    f_val.append(eval_f(x[1]))

    while True:
        is_less = f_val[-1] < f_val[-2]
        print(f"{k + 1:<5} | {current_delta:<8} | {x[-1]:<10.4f} | {f_val[-1]:<12.6f} | {str(is_less):<15}")

        if is_less:
            k += 1
            next_x = x[-1] + (2**k) * current_delta
            x.append(next_x)
            f_val.append(eval_f(next_x))
        else:
            if p == 0 and k == 0:
                p += 1
                current_delta = -current_delta
                x.pop()
                f_val.pop()
                x.append(x[0] + current_delta)
                f_val.append(eval_f(x[-1]))
            else:
                if k == 0:
                    a, b = x[0] - abs(current_delta), x[0] + abs(current_delta)
                else:
                    a, b = x[-3], x[-1]

                a, b = min(a, b), max(a, b)
                print(f"=> Знайдено інтервал невизначеності: [{a:.4f}, {b:.4f}], Nf = {nf}\n")
                return a, b, nf


# 2. Метод дихотомії
def dichotomy(a, b, sigma, eps):
    nf = 0

    def eval_f(val):
        nonlocal nf
        nf += 1
        return f(val)

    print("Метод дихотомії")
    print(f"{'k':<3} | {'x1':<9} | {'x2':<9} | {'f(x1)':<11} | {'f(x2)':<11} | {'[a, b]':<20} | {'L':<9}")
    print("-" * 88)

    k = 0
    L = b - a
    print(f"{k:<3} | {'-':<9} | {'-':<9} | {'-':<11} | {'-':<11} | [{a:.4f}, {b:.4f}]     | {L:.5f}")

    while L > sigma:
        k += 1
        x1 = (a + b) / 2 - eps / 2
        x2 = x1 + eps

        f1 = eval_f(x1)
        f2 = eval_f(x2)

        if f1 < f2:
            b = x2
        else:
            a = x1

        L = b - a
        print(f"{k:<3} | {x1:<9.5f} | {x2:<9.5f} | {f1:<11.6f} | {f2:<11.6f} | [{a:.4f}, {b:.4f}]     | {L:.5f}")

    x_min = (a + b) / 2
    f_min = eval_f(x_min)
    print(f"=> Мінімум x* = {x_min:.5f}, f(x*) = {f_min:.6f}, ітерацій = {k}, Nf = {nf}\n")
    return x_min, f_min, k, nf


# 3. Метод половинного поділу (успадкування f(xm))
def half_division(a, b, sigma):
    nf = 0

    def eval_f(val):
        nonlocal nf
        nf += 1
        return f(val)

    print("Метод половинного поділу")
    print(f"{'k':<3} | {'x1':<9} | {'xm':<9} | {'x2':<9} | {'f(x1)':<11} | {'f(xm)':<11} | {'f(x2)':<11} | {'L':<9}")
    print("-" * 98)

    k = 0
    L = b - a
    xm = (a + b) / 2
    fm = eval_f(xm)

    print(f"{k:<3} | {'-':<9} | {xm:<9.5f} | {'-':<9} | {'-':<11} | {fm:<11.6f} | {'-':<11} | {L:.5f}")

    while L > sigma:
        k += 1
        x1 = a + L / 4
        x2 = b - L / 4

        f1 = eval_f(x1)
        f2 = eval_f(x2)

        print(f"{k:<3} | {x1:<9.5f} | {xm:<9.5f} | {x2:<9.5f} | {f1:<11.6f} | {fm:<11.6f} | {f2:<11.6f} | {L:.5f}")

        if f1 < fm:
            b = xm
            xm = x1
            fm = f1
        elif f2 < fm:
            a = xm
            xm = x2
            fm = f2
        else:
            a = x1
            b = x2

        L = b - a

    x_min = (a + b) / 2
    f_min = eval_f(x_min)
    print(f"=> Мінімум x* = {x_min:.5f}, f(x*) = {f_min:.6f}, ітерацій = {k}, Nf = {nf}\n")
    return x_min, f_min, k, nf


if __name__ == "__main__":
    x0 = -0.55
    delta = 0.1
    sigma = 0.01
    eps = 0.001

    a_svenn, b_svenn, nf_svenn = svenn(x0, delta)
    x_dich, f_dich, k_dich, nf_dich = dichotomy(a_svenn, b_svenn, sigma, eps)
    x_half, f_half, k_half, nf_half = half_division(a_svenn, b_svenn, sigma)

    print("=" * 75)
    print("ПОРІВНЯННЯ МЕТОДІВ ЗА КІЛЬКІСТЮ ОБЧИСЛЕНЬ ФУНКЦІЇ (Nf)")
    print("=" * 75)
    print(f"{'Метод':<26} | {'Ітерацій':<10} | {'Nf':<6} | {'x*':<10} | {'f(x*)':<12}")
    print("-" * 75)
    print(f"{'Свенн (локалізація)':<26} | {'-':<10} | {nf_svenn:<6} | {'-':<10} | {'-':<12}")
    print(f"{'Дихотомія':<26} | {k_dich:<10} | {nf_dich:<6} | {x_dich:<10.5f} | {f_dich:<12.6f}")
    print(f"{'Половинний поділ':<26} | {k_half:<10} | {nf_half:<6} | {x_half:<10.5f} | {f_half:<12.6f}")
    print("-" * 75)
    print(f"Різниця Nf (Дихотомія - Половинний поділ): {nf_dich - nf_half}")