import math
import datos as datos
import calculos as cb

num = (datos.n * cb.sum_xy) - (cb.sum_x * cb.sum_y)
den = math.sqrt((datos.n * cb.sum_x2 - cb.sum_x**2) * (datos.n * cb.sum_y2 - cb.sum_y**2))
r = num / den