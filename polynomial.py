from numpy.polynomial.polynomial import polyfromroots

j = complex(0, 1)
eq = polyfromroots((-10, -7 + j*7, -7 - j*7))
print(eq)