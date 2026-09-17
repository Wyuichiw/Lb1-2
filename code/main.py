import math

def f(x):
    return (2 * x + 1) * (3 * x + 2) * math.cbrt(3 * x + 2)
# Свенн

def svenn(x0, delta):
    print("Алгоритм Свенна ")
    print(f"{'k':<5} | {'Delta':<8} | {'x_k':<10} | {'f(x_k)':<10} | {'f_new < f_old':<15}")
    print("-" * 60)
    
    x = [x0]
    f_val = [f(x0)]
    k = 0
    p = 0
    
    print(f"{k:<5} | {delta:<8} | {x[0]:<10.4f} | {f_val[0]:<10.4f} | {'-':<15}")
    
    current_delta = delta
    x.append(x[0] + current_delta)
    f_val.append(f(x[1]))
    
    while True:
        is_less = f_val[-1] < f_val[-2]
        print(f"{k+1:<5} | {current_delta:<8} | {x[-1]:<10.4f} | {f_val[-1]:<10.4f} | {str(is_less):<15}")
        
        if is_less:
            k += 1
            next_x = x[-1] + (2**k) * current_delta
            x.append(next_x)
            f_val.append(f(next_x))
        else:
            if p == 0 and k == 0:
                p += 1
                current_delta = -current_delta 
                x.pop() 
                f_val.pop()
                x.append(x[0] + current_delta)
                f_val.append(f(x[-1]))
            else:
                if k == 0:
                    a, b = x[0] - abs(current_delta), x[0] + abs(current_delta)
                else:
                    a, b = x[-3], x[-1] 
                
                a, b = min(a, b), max(a, b)
                print(f"=> Знайдено інтервал невизначеності: [{a:.4f}, {b:.4f}]\n")
                return a, b


# дихотомія

def dichotomy(a, b, sigma, eps):
    print("Метод дихотомії")
    print(f"{'k':<3} | {'x1':<8} | {'x2':<8} | {'f(x1)':<8} | {'f(x2)':<8} | {'[a, b]':<18} | {'L':<8}")
    print("-" * 75)
    
    k = 0
    L = b - a
    print(f"{k:<3} | {'-':<8} | {'-':<8} | {'-':<8} | {'-':<8} | [{a:.4f}, {b:.4f}]   | {L:.4f}")
    
    while L > sigma:
        k += 1
        x1 = (a + b) / 2 - eps / 2
        x2 = x1 + eps
        
        f1 = f(x1)
        f2 = f(x2)
        
        if f1 < f2:
            b = x2
        else:
            a = x1
            
        L = b - a
        print(f"{k:<3} | {x1:<8.4f} | {x2:<8.4f} | {f1:<8.4f} | {f2:<8.4f} | [{a:.4f}, {b:.4f}]   | {L:.4f}")
        
    x_min = (a + b) / 2
    print(f"=> Мінімум x* = {x_min:.5f}, f(x*) = {f(x_min):.5f}\n")
    return x_min


# пол поділ

def half_division(a, b, sigma):
    print("Метод половинного поділу")
    print(f"{'k':<3} | {'x1':<8} | {'xm':<8} | {'x2':<8} | {'f(x1)':<8} | {'f(xm)':<8} | {'f(x2)':<8} | {'L':<8}")
    print("-" * 80)
    
    k = 0
    L = b - a
    xm = (a + b) / 2
    fm = f(xm)
    
    print(f"{k:<3} | {'-':<8} | {'-':<8} | {'-':<8} | {'-':<8} | {'-':<8} | {'-':<8} | {L:.4f}")
    
    while L > sigma:
        k += 1
        x1 = a + L / 4
        x2 = b - L / 4
        
        f1 = f(x1)
        f2 = f(x2)
        
        print(f"{k:<3} | {x1:<8.4f} | {xm:<8.4f} | {x2:<8.4f} | {f1:<8.4f} | {fm:<8.4f} | {f2:<8.4f} | {L:.4f}")
        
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
    print(f"=> Мінімум x* = {x_min:.5f}, f(x*) = {f(x_min):.5f}\n")
    return x_min


# ГОЛОВНИЙ БЛОК 
if __name__ == "__main__":

    x0 = -0.55
    delta = 0.1 
    

    a_svenn, b_svenn = svenn(x0, delta)
    

    sigma = 0.01 
    eps = 0.001  
    
 
    dichotomy(a_svenn, b_svenn, sigma, eps)
    

    half_division(a_svenn, b_svenn, sigma)