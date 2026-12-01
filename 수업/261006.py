# import numpy as np
# import matplotlib.pyplot as plt

# theta = np.linspace(0., np.pi*1, 100)

# f= lambda th: np.sin(th)*np.cos(th)
# plt.polar(theta, f(theta), c='k')
# plt.title('Polar Plot of sin(x)cos(x)')
# plt.show()


#그래프 피팅
# import os
# os.chdir(os.path.abspath(os.path.dirname(__file__)))

# import numpy as np
# import matplotlib.pyplot as plt
# x=[]
# y=[]

# with open('input.csv','r') as f:
#     for line in f.readlines():
#         _x,_y= [float(i) for i in line.split(' ')]
#         x.append(_x)
#         y.append(_y)
# # coefficients = np.polyfit(x,y,2)    # 2는 다항식의 차수
# # poly_eq = np.poly1d(coefficients)

# # # 피팅된 함수에 따라 y값을 계산
# # y_fit = poly_eq(x)

# # # 원래 데이터와 피팅된 함수를 그래프로 표현
# # plt.scatter(x,y,label='Original Data', color='blue')    #원본데이터(산점도)
# # plt.plot(x,y_fit, label='Fitted Polynomial', color='pink')  #피팅된 다항식

# # plt.xlabel('x')
# # plt.ylabel('y')
# # plt.legend()
# # plt.title(f'Polynomial Fit (Degree: 2)\nEquation: {coefficients[0]:.2f}x^2+{coefficients[1]:.2f}x+{coefficients[2]:.2f}')
# # plt.grid(True)
# # plt.show()

# #y_append까지 똑같이 사용
# degs = [1,2,3,4,5,8,14,18]
# new_x=np.linspace(0,1)
# plt.figure(figsize=(8,10))
# for idx, deg in enumerate(degs):
#     coef = np.polyfit(x,y,deg)  #계수연산
#     fit = np.poly1d(coef)   #연산한 계수를 함수로 만듦
#     # R^2값 계산
#     sst = np.sum(np.power(y-np.average(y),2))
#     ssr = np.sum(np.power(y-fit(x),2))
#     sqr = 1 - (ssr/sst)
#     print(f'====== DEG: {deg}, R^2:{sqr:.3f} ======')
#     print(coef)

#     ax = plt.subplot(4,2,idx+1)
#     ax.set_xlim(0,1)
#     ax.set_ylim(-1,1)
#     ax.text(0.05, -0.9, f'DEG: {deg}, $R^2$:{sqr:.3f}', fontsize=10)
#     ax.plot(x,y,'.k')
#     ax.plot(new_x,fit(new_x), '--r', label='DEG: {}'.format(deg))
# plt.savefig('01_data_fitting.png', bbox_inches='tight')
# plt.show()



# # 원본과 도함수 그래프
# import matplotlib.pyplot as plt
# import numpy as np

# def f(x):
#     return np.sin(x)

# def g(func, x):
#     y = []
#     h= 0.01
#     for _x in x:
#         y.append((func(_x+h) - func(_x))/h)
#     return np.array(y)

# if __name__ == '__main__':
#     x = np.linspace(-10,10,500)
#     ax1 = plt.subplot(2,1,1)
#     ax1.set_title("Original function")
#     ax1.set_xlim(0,10)
#     ax1.set_ylim(-1.5,1.5)
#     ax1.axes.xaxis.set_ticklabels([])
#     ax1.plot(x,f(x))
#     ax1.grid(True)
#     ax2 = plt.subplot(2,1,2)
#     ax2.set_title("Differential function")
#     ax2.set_xlim(0,10)
#     ax2.set_ylim(-1.5,1.5)
#     ax2.plot(x,g(f,x))
#     ax2.grid(True)
#     plt.show()      # 따로

#     fig, ax= plt.subplots()
#     ax.set_title('Original & Differential Functions')
#     ax.set_xlim(-10,10)
#     ax.set_ylim(-1.5,1.5)
#     ax.plot(x,f(x),label='Original function (sinx)', color='blue')
#     ax.plot(x,g(f,x), label = 'Differential function',color='pink',linestyle='dashed')
#     ax.grid(True)
#     ax.legend()
#     plt.show()      # 한번에



import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))

import numpy as np
import matplotlib.pyplot as plt
x=[]
y=[]

with open('input.csv','r') as f:
    for line in f.readlines():
        _x,_y = [float(i) for i in line.split(' ')]
        x.append(_x)
        y.append(_y)

def g(x,y):
    new_x = []
    new_y = []
    for idx in range(len(x)-1):
        new_x.append((x[idx]+x[idx+1])/2)
        new_y.append((y[idx+1]-y[idx]) /(x[idx+1]-x[idx]))
    return new_x, new_y

if __name__ == '__main__':
    fit = np.poly1d(np.polyfit(x,y,2))
    fit_x = np.linspace(0,1)
    fit_y = fit(fit_x)

    ax1 = plt.subplot(2,1,1)
    ax1.set_title("Original function")
    ax1.set_xlim(0,1)
    ax1.set_ylim(-2,2)
    ax1.axes.xaxis.set_ticklabels([])
    ax1.plot(fit_x,fit_y,'k--')
    ax1.scatter(x,y)
    ax1.grid(True)

    ax2 = plt.subplot(2,1,2)
    ax2.set_title("Differential function")
    ax2.set_xlim(0,1)
    ax2.set_ylim(-20,20)
    ax2.plot(fit_x[:-1], np.diff(fit_y) / (fit_x[1]-fit_x[0]), 'k--')

    new_x, new_y = g(x,y)   # g(x,y) 함수의 결과를 두 개의 변수로 저장
    ax2.scatter(new_x, new_y)   #ax2.scatter에 두 변수를 튜플 형태로 전달
    ax2.grid(True)
    plt.show()