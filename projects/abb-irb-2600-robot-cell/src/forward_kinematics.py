import math
from sympy import *
init_printing()

q1, q2, q3, q4, q5, q6 = symbols('q1 q2 q3 q4 q5 q6')
l1, l2, l3, l4, l5, l6, l7 = symbols('l1 l2 l3 l4 l5 l6 l7')

# Перепишем DH без строк и math.radians — через pi
def DH_sym(alpha, a, theta, d):
    return Matrix([
        [cos(theta), -sin(theta)*cos(alpha),  sin(theta)*sin(alpha), a*cos(theta)],
        [sin(theta),  cos(theta)*cos(alpha), -cos(theta)*sin(alpha), a*sin(theta)],
        [0,           sin(alpha),             cos(alpha),            d],
        [0,           0,                      0,                     1]
    ])
# q1 = 17*pi/180
# q2 = 24*pi/180
# q3 = 33*pi/180
# q4 = -16*pi/180
# q5 = 72*pi/180
# q6 = 18*pi/180
#
#l1 = 445
#l2 = 150
#l3 = 700
#l4 = 250
#l5 = 115
#l6 = 545
#l7 = 85

#O1 = DH_sym(0, 0, -q1 + pi/2, l1)
#O2 = DH_sym(-q2, l2, 0, l3)
#O3 = DH_sym(-q3, 0, 0, l4)
#O4 = DH_sym(0, l5, -pi/2 - q4, 0)
#O5 = DH_sym(-q5, 0, pi/2, l6)
#O6 = DH_sym(0, 0, q6, l7)

O1 = DH_sym(0, 0, q1, l1)
O2 = DH_sym(q2, l2, -90, 0)
O3 = DH_sym(q3, 150, 0, l3)
O4 = DH_sym(q4, l5, 90, l4)
O5 = DH_sym(90, 0, q5, l6)
O6 = DH_sym(q6, 0, 0, l7)

O7 = O1 * O2 * O3 * O4 * O5 * O6

# Вывод поэлементно, БЕЗ упрощения:
for i in range(4):
    for j in range(4):
        print(f"O7[{i},{j}] =")
        pprint(O7[i, j])
        print()

# print(O7[0,3].evalf(), O7[1,3].evalf(), O7[2,3].evalf())
