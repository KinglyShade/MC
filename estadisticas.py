import math
import datos as datos
import calculos as cb
import regresion as regresion

termino_error = (cb.sum_y2 - (regresion.a * cb.sum_y) - (regresion.b * cb.sum_xy)) / (datos.n - 2)
s_xy = math.sqrt(termino_error)


r_num = (datos.n * cb.sum_xy) - (cb.sum_x * cb.sum_y)
r_den = math.sqrt((datos.n * cb.sum_x2 - cb.sum_x**2) * (datos.n * cb.sum_y2 - cb.sum_y**2))
r = r_num / r_den