import datos as datos

sum_x = sum(datos.x)
sum_y = sum(datos.y)
sum_xy = sum(val_x * val_y for val_x, val_y in zip(datos.x, datos.y))
sum_x2 = sum(val_x**2 for val_x in datos.x)
sum_y2 = sum(val_y**2 for val_y in datos.y)

media_x = sum_x / datos.n
media_y = sum_y / datos.n