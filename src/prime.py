from random import randint

def slow_prime(num):
    flag = True
    if num > 1:
        for i in range(2, num):
            if (num % i) == 0:
                flag = False
    return flag

def random_number():
    return randint(10000000, 100000000)