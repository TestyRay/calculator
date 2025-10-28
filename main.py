import math

from calculator.basic import add, subtract
from calculator.advanced import power, square_root
from calculator.basic import multiply
from calculator.trigonometry import sin, cos, tan

print(add(2, 3))             # Вывод: 5
print(subtract(5, 2))        # Вывод: 3
print(power(2, 3))           # Вывод: 8
print(square_root(16))             # Вывод: 4.0
print(multiply(4, 5))        # Вывод: 20

print(sin(math.pi / 2))  # Вывод: 1.0
print(cos(0))            # Вывод: 1.0
print(tan(math.pi / 4))  # Вывод: 1.0