n = 10

a, b = 1, 1

for _ in range(n-2):
    a, b = b , a + b

print(a)


from fibonacci import fibo_recursion
from fibonacci import fibo_forloop

fibo_forloop(10)
fibo_recursion(10)