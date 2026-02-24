import math
import datos as datos
import calculos as cb
import pendiente as p
import intercepto as i

numerador = cb.sum_y2 - (i.a * cb.sum_y) - (p.b * cb.sum_xy)
s_xy = math.sqrt(numerador / (datos.n - 2))