# import os

# os.chdir(os.path.abspath(os.path.dirname(__file__)))

# import matplotlib.pyplot as plt

# x=[]
# y=[]

# with open("input.csv","r") as f:
#     for line in f.readlines():
#         items = line.split(' ')
#         x.append(float(items[0]))
#         y.append(float(items[1]))

# if __name__ == '__main__':
#     plt.scatter(x,y)
#     plt.xlim(0,1)
#     plt.ylim(-1.5,1.5)
#     plt.grid(True)
#     plt.show()



# import numpy as np
# import matplotlib.pyplot as plt
# x=np.linspace(0,5)
# f=lambda x: np.cos(x)*np.cosh(x)-1
# plt.plot(x,f(x))
# plt.grid()
# plt.xlabel('x')
# plt.ylabel('f(x)')
# plt.title('Plot of cos(x)*cosh(x)-1')
# plt.show()



# import numpy as np
# import matplotlib.pyplot as plt

# year, nspots, sd, n1, n2 = np.loadtxt('C:/Users/User/Desktop/학교/4-2/전산물리학/pythonpractice/문법/SN_y_tot_V2.0.csv', \
#                                       delimiter=';',unpack=True)
# plt.plot(year,nspots)
# plt.show()



# import matplotlib.pyplot as plt

# x = [1,2,3]
# y = [3,1,4]
# z = [3,2,3]
# plt.plot(x,y,marker='s',markeredgecolor='r',markerfacecolor='g',label='y')
# plt.plot(x,z,marker='s',ls='--',mec='k',mfc='w',label='z')
# plt.legend(loc='lower right')
# plt.show()
