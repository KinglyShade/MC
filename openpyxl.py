from openpyxl import Workbook
import datos as d
import calculos as c
import pendiente as p
import intercepto as i

wb = Workbook()
ws = wb.active

ws.append(['x', 'y'])
for vx, vy in zip(d.x, d.y):
    ws.append([vx, vy])

ws['d1'] = i.a
ws['d2'] = p.b
ws['d3'] = 'y = ' + str(i.a) + ' + ' + str(p.b) + 'x'

wb.save('resultado.xlsx')
