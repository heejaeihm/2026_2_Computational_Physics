# import numpy as np
# import matplotlib.pyplot as plt
# from scipy.integrate import trapezoid

# h=0.01
# min_x=1
# max_x=5

# def f(x):
#     return 3*x**2 +2*x + 6

# def int_f(func, x_min, x_max, h):
#     output = 0
#     x = np.arange(x_min, x_max+h, h)
#     for idx in range (len(x)-1):
#         output += (func(x[idx])+func(x[idx+1]))* h/2
#     return output

# if __name__ == '__main__':
#     x = np.linspace(0,8)
#     x_inf = np.arange(min_x,max_x+h,h)
#     y_inf=f(x_inf)
#     x_inf = np.concatenate(([x_inf[0]],x_inf, [x_inf[-1]]))
#     y_inf = np.concatenate(([0],y_inf,[0]))

#     plt.plot(x,f(x))
#     plt.fill(x_inf,y_inf,'r',alpha=0.5)
#     plt.text(0.1,55, f'TZ int: {int_f(f,min_x,max_x,h):.3f}')
#     plt.text(0.1,65, f'SCIPY: {trapezoid(f(x_inf),x_inf,h):.3f}')
#     plt.grid(True)
#     plt.xlim(0,8)
#     plt.ylim(0,200)
#     plt.show()



# import numpy as np

# arr1=np.array([1,2,3])
# arr2=np.array([4,5,6])
# result = np.concatenate((arr1,arr2))
# print(result)

# arr3 = np.array([[1,2],[3,4]])
# arr4 = np.array([[5,6],[7,8]])
# result_axis0 = np.concatenate((arr3,arr4), axis=0)
# result_axis1 = np.concatenate((arr3,arr4), axis=1)
# print(result_axis0)
# print(result_axis1)



# import matplotlib.pyplot as plt
# import numpy as np

# from trap1_function import trap1

# def f(t):
#     return t* np.cos(t)

# t,y = trap1(f,0., np.pi/2)

# plt.plot(t,y,label = 'Integral of f(t)',color='blue')
# plt.plot(t,f(t),label='f(t)', color = 'red', linestyle='--')
# plt.xlabel('t')
# plt.ylabel('Value')
# plt.title('Plot of f(t) and its integral over time')
# plt.legend()
# plt.grid()
# plt.show()


# import numpy as np
# from trap1_function import trap2

# stdnormdens = lambda z: 1 / np.sqrt(2*np.pi)*np.exp(-1/2*z**2)
# a = -1.3
# b = -0.3
# P = trap2(stdnormdens,a,b)
# print('probability - {0:6.1f}%'.format(P*100))




