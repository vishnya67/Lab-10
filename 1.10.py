def reverse_number(n, reversed_n=0):
    if n == 0:
        return reversed_n
    return reverse_number(n // 10, reversed_n * 10 + (n % 10))
num = 1234
result = reverse_number(num)
print(result)