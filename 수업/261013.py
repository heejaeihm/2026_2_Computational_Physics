# import scipy.stats
# print(scipy.stats.norm(0,1).cdf(0.32))
# print(scipy.stats.norm(0,1).ppf(0.6255158347233201))

# from scipy import stats
# mu = 100
# sigma =10
# a = 75
# b = 95

# f=stats.norm.pdf(b,mu,sigma)
# print('normal density = {0:6.4f}'.format(f))

# cp1 = stats.norm.cdf(b,mu,sigma)
# cp2 = stats.norm.cdf(a,loc=mu,scale=sigma)
# p = cp1-cp2
# print('probability = {0:5.1f}%'.format(p*100))



# import numpy as np
# import matplotlib.pyplot as plt

# G=9.81
# m=1
# c=0.1

# def terminal_velocity(t,v):
#     dvdt=(m*G-c*(v**2))/m
#     return dvdt

# def euler(f,x0,xmax,y0,h):
#     x=x0
#     y=y0
#     xsol=np.array([x])
#     ysol=np.array([y])
#     n=int((xmax-x0)/h)
#     for i in range(n):
#         y = y + h*f(x,y)
#         x=x+h
#         xsol = np.append(xsol,x)
#         ysol = np.append(ysol,y)
#     return xsol, ysol

# h=[0.5,0.1,0.01]
# x1,y1 = euler(terminal_velocity,0,5,0,h[0])
# x2,y2 = euler(terminal_velocity,0,5,0,h[1])
# x3,y3 = euler(terminal_velocity,0,5,0,h[2])
# plt.plot(x1,y1,color='pink',linestyle='dotted',label=r'h=0.5')
# plt.plot(x2,y2,color='green',linestyle='--',label=r'h=0.1')
# plt.plot(x3,y3,color='blue',linestyle='-',label=r'h=0.01')
# plt.xlabel(r'$t$')
# plt.ylabel(r'velocity')
# plt.ylim([-0.5,12])
# plt.title('terminal velocity')
# plt.legend()
# plt.show()



# import numpy as np
# import matplotlib.pyplot as plt
# from euler_function import euler

# def f(t,y):
#     dy = -0.05 * y + 2
#     return dy

# t0 = 0
# tf = 80
# y0 = 0
# h = 0.1
# t, y = euler(f,y0,t0,tf,h)

# def fa(t):
#     return 40*(1-np.exp(-0.05*t))

# ta = np.linspace(t0,tf)

# plt.scatter(t,y,c='pink',marker='o',label='Euller Method')
# plt.plot(ta, fa(ta),c='k',ls='--',label = 'True Solution')
# plt.grid()
# plt.title('Comparison of True solution and quadratrue by Euler method')
# plt.xlabel('$t$')
# plt.ylabel('$y$')
# plt.legend()
# plt.show()




import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 3*x - np.cos(x)

def df(x):
    return 3 + np.sin(x)

def newton_method(x0,f,df):
    return x0-(f(x0)/df(x0))*0.2

if __name__ == '__main__':
    x = np.linspace(0,1)
    solution_0 = 0.5
    solutions = []
    for idx in range(100):
        solution_0 = newton_method(solution_0,f,df)
        solutions.append(solution_0)
    plt.figure()
    plt.stem(
        solutions,
        np.cos(np.array(solutions)),
        linefmt='k--',
        markerfmt='ko',
        basefmt=' ',
        label = f'[{idx: 2d}] Newton method'
    )
    plt.plot(x,3*x,label='$3x$')
    plt.plot(x,np.cos(x), label="$\cos x$")
    plt.xlim(0,1)
    plt.ylim(0,2.5)
    plt.grid(True)
    plt.legend()
    plt.savefig(f'newton_method_1.png',bbox_inches='tight')
    plt.show()