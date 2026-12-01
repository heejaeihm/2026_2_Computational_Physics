# import numpy as np
# import matplotlib.pyplot as plt

# x = np.linspace (0,np.pi,100)
# fun1 = lambda x: np.sin(x)
# fun2 = lambda x: np.cos(x)

# plt.figure()
# plt.plot(x,fun1(x),c='k',label='sin(x)')
# plt.plot(x,fun2(x),c='k',ls='--',label='cos(x)')
# plt.grid()
# plt.xlabel('x')
# plt.ylabel('sin(x) and cos(x)')
# plt.title('trig functions')
# plt.legend

# plt.figure()
# plt.plot(fun1(x),fun2(x),c='k')
# plt.grid()
# plt.xlabel('sin(x)')
# plt.ylabel('cos(x)')
# plt.title('cos(x) vs sin(x) for x=0 to pi')

# plt.show()



# # histogram
# import os
# os.chdir(os.path.abspath(os.path.dirname(__file__)))

# import numpy as np
# import matplotlib.pyplot as plt

# data = np.loadtxt('hist.csv')
# n,bins,p = plt.hist(data, bins=40, color='b')
# plt.xlim(0,12)
# plt.title('Energy Spectrum')
# plt.xlabel('Energy(keV)')
# plt.ylabel('Intensity #')
# plt.grid()
# plt.show()



# # 높은값-->낮은값 막대그래프
# import os
# os.chdir(os.path.abspath(os.path.dirname(__file__)))

# import numpy as np
# import matplotlib.pyplot as plt

# data = np.loadtxt('wind.csv', dtype={'names': ('country', 'capacity'), 'formats': ('U20', 'f8')}, delimiter=',')

# countries = data['country']
# capacity=data['capacity']

# plt.figure()
# plt.bar(countries, capacity, color='b')

# plt.xlim(-0.5, len(countries) - 0.5)
# plt.ylim(0, 240)
# plt.title('Wind Power Capacity Ranking (2021)')
# plt.xlabel('Country')
# plt.ylabel('Capacity (GW)')
# plt.grid()
# plt.show()


# 2차원 히스토그램
# libararies
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# create data
size = 100000
df = pd.DataFrame({
    'x':np.random.normal(size=size),
    'y':np.random.normal(size=size)
})
df.head()
print(df.head())

# df에서 x와 y를 가져온다
x = df['x']
y = df['y']

# 2D 히스토그램을 axs[0,0]에 그리기
plt.hist2d(x,y,bins=(100,100), cmap=plt.cm.jet)
plt.title('2D Histogram')
plt.show()


