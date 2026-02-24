import calculos as cb
import pendiente as p
import intercepto as i
import error as e
import correlacion as c

print("totales de las sumatorias")
print(f"suma de x = {cb.sum_x}")
print(f"suma de y = {cb.sum_y}")
print(f"suma de xy = {cb.sum_xy}")
print(f"suma de x² = {cb.sum_x2}")
print(f"suma de y² = {cb.sum_y2}")

print("\ndatos de la línea de tendencia")
print(f"valor de la pendiente (b) = {p.b:.2f}")
print(f"valor del intercepto (a) = {i.a:.2f}")
print(f"fórmula matemática: y = {i.a:.2f} + {p.b:.2f}x")

print("\nestadísticas de fiabilidad")
print(f"error típico (sxy) = {e.s_xy:.4f}")
print(f"fuerza de correlación (r) = {c.r:.2f}")

print("\nestimación de resultados")
y_pred = i.a + (p.b * 6)
print(f"predicción de y = {y_pred:.2f}")
print(f"ventas proyectadas = ${y_pred * 100000:,.0f} usd")