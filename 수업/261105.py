# import matplotlib.pyplot as plt
# from scipy import stats

# x = [5,7,8,7,2,17,2,9,4,11,12,9,6]
# y = [99,86,87,88,111,86,103,87,94,78,77,85,86]

# plt.scatter(x,y)
# plt.show()

# slope, intercept, r, p, std_err = stats.linregress(x,y)

# def myfunc(x):
#     return slope * x + intercept

# prediction = myfunc(10)     # X =10일 때 Y=85.6 예측
# print(prediction)

# mymodel = list(map(myfunc,x))

# plt.scatter(x,y)
# plt.plot(x,mymodel)
# plt.show()

# plt.scatter(x,y,color='blue',label='Data Points')
# plt.plot(x,mymodel,color='red',label=f'REgression Line (r={r:.2f}, std_err={std_err:.2f})')
# plt.legend()
# plt.xlabel('X')
# plt.ylabel('Y')
# plt.title('Linear Regression Plot')
# plt.show()





# import numpy
# import matplotlib.pyplot as plt
# from sklearn.metrics import r2_score

# x=[1,2,3,5,6,7,8,9,10,12,13,14,15,16,18,19,21,22]
# y=[100,90,80,60,60,55,60,65,70,70,75,76,78,79,90,99,99,100]
# # plt.scatter(x,y)
# # plt.show()

# mymodel = numpy.poly1d(numpy.polyfit(x,y,3))
# myline = numpy.linspace(1,22,100)
# r2=r2_score(y,mymodel(x))

# plt.scatter(x,y,color='blue',label='Data Points')
# plt.plot(myline,mymodel(myline),color='red',label=f'Regression Line(R^2 = {r2:.2f})')

# plt.xlabel('X')
# plt.ylabel('Y')
# plt.title('Polynomial Regression with R^2 score')
# plt.legend()
# plt.show()



import numpy as np
from matplotlib import pyplot as plt

print(np.pi)
N=100
X=np.linspace(0,2*np.pi, N).reshape(N,1)
print(X[:5])

y=np.sin(X)
plt.plot(X,y)
plt.scatter(X,y)
plt.show()