import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))
import pandas as pd
from sklearn.datasets import load_iris
iris_dataset = load_iris()

# type(iris_dataset)
# print('key value from iris dataset:',iris_dataset.keys())

# print(iris_dataset['DESCR'][:500]+'\n...')

# print('feature names value from iris_dataset:', iris_dataset['feature_names'])
# print('target names value from iris_dataset:',iris_dataset['target_names'])


iris=pd.read_csv('iris.csv')
print(iris.head())

x_iris=  iris[['sepal.length','sepal.width','petal.length','petal.width']]
y_iris= iris[['variety']]


from sklearn.model_selection import train_test_split
x_train, x_test, y_train, y_test = train_test_split(x_iris, y_iris, test_size=0.3, random_state=0)
print('x_train 크기: {}'.format(x_train.shape))
print('y_train 크기: {}'.format(y_train.shape))

print('x_test 크기: {}'.format(x_test.shape))
print('y_test 크기: {}'.format(y_test.shape))

from sklearn.neighbors import KNeighborsClassifier
knn = KNeighborsClassifier(n_neighbors=3)

x_train
y_train
print(y_train.shape)
print(y_train.values.ravel().shape)


knn.fit(x_train, y_train.values.ravel())

import numpy as np

our_x = np.array([[5,2.9,1,0.2]])
our_x

prediction = knn.predict(our_x)
print('예측: {}'.format(prediction))

y_pred = knn.predict(x_test)
print('테스트 세트에 대한 예측값:\n {}'.format(y_pred))

y_test_flatten = np.array(y_test).flatten()

print('테스트 세트의 정확도: {:.2f}'.format(np.mean(y_pred == y_test_flatten)))
print('테스트 세트의 정확도: {:.2f}'.format(knn.score(x_test, y_test_flatten)))