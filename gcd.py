"""
CISC 131 Lab 9 - Ian Olson and Oscar Diaz

Finds the factors of a number and the greatest common divisor of two numbers.
"""
def main():
    print(factors(10))
    listerine = [1, 2, 3, 4, 5]
    print(exists(1, listerine))
    print(gcd(15, 25))

def factors(num):
    div = []
    for i in range(1, num+1):
        if num % i == 0:
            div.append(i)
    return div

def exists(val, listerine):
    bol = False
    for i in range(len(listerine)):
        if val == listerine[i]:
            bol = True
    return bol

def gcd(int_1, int_2):
    common = []
    first = factors(int_1)
    second = factors(int_2)
    for i in range(len(first)):
        if exists(first[i], second):
            common.append(first[i])
    return max(common)

main()
