import pandas as pd
import numpy as np
import datos as d

df = pd.DataFrame({'x': d.x, 'y': d.y})
n = len(df)
sx = df['x'].sum()
sy = df['y'].sum()
sxy = (df['x'] * df['y']).sum()
sx2 = (df['x']**2).sum()
sy2 = (df['y']**2).sum()
mx = df['x'].mean()
my = df['y'].mean()

b = (sxy - (n * mx * my)) / (sx2 - (n * (mx**2)))
a = my - (b * mx)
r = df['x'].corr(df['y'])
sxy_e = np.sqrt((sy2 - (a * sy) - (b * sxy)) / (n - 2))

print(a)
print(b)
print(r)
print(sxy_e)
