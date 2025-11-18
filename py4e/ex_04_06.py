hours = input()
rate = input()

h = float(hours)
r = float(rate)


def computepay(h, r):
    if h <= 40 :
        pay = h * r
        return pay
    else :
        pay =  40*r + (h - 40)* 1.5 * r
        return pay


p = computepay(h, r)
print("Pay", p)