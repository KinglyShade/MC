import datos as datos
import calculos as cb

numerador = cb.sum_xy - (datos.n * cb.media_x * cb.media_y)
denominador = cb.sum_x2 - (datos.n * (cb.media_x**2))
b = numerador / denominador