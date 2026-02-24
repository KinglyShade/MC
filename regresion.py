import datos as datos
import calculos as cb


numerador_b = cb.sum_xy - (datos.n * cb.media_x * cb.media_y)
denominador_b = cb.sum_x2 - (datos.n * (cb.media_x**2))
b = numerador_b / denominador_b


a = cb.media_y - (b * cb.media_x)