# import module260922
# module260922.price(3)
# module260922.price_morning(4)
# module260922.price_soldier(5)

# import package260922.thailand
# trip_to = package260922.thailand.tp()   #패키지.모듈.클래스
# trip_to.detail()



# # glob : 경로 내의 폴더/파일 목록 조회 (윈도우 dir)
# import glob
# print(glob.glob('*.py'))    # 확장자가 .py인 모든 파일

# # os : 운영체제에서 제공하는 기본 기능
# import os
# print(os.getcwd())  # 현재 디렉토리 표시


# folder = 'sample_dir'
# import os

# if os.path.exists(folder):
#     print('이미 존재하는 폴더입니다.')
#     os.rmdir(folder)
#     print(folder, '폴더를 삭제하였습니다.')
# else:
#     os.makedirs(folder)  # 폴더생성
#     print(folder, '폴더를 생성하였습니다.')
# print(os.listdir())


# import time
# print(time.localtime())
# print(time.strftime('%Y-%m-%d %H:%M:%S'))
# import datetime
# today = datetime.date.today()       #오늘날짜저장
# td = datetime.timedelta(days=100)   #100일저장
# print('100일은', today+td)          # 100일후



# import numpy as np
# import matplotlib.pyplot as plt

# def func(x):
#     return np.sin(x)

# if __name__ == '__main__':
#     x = np.linspace(0, np.pi * 3, 1000)
#     plt.plot(x, func(x))
#     plt.grid(True)
#     plt.show()


import numpy as np
import matplotlib.pyplot as plt

# #y=3x+2
# if __name__ == "__main__":
#     x = np.linspace(0,5)
#     y = 3*x+2
#     plt.plot(x,y)
#     plt.grid(True)
#     plt.show()

# y=cosx
def func(x):
    return np.cos(x)
def func(x):
    return x

if __name__ == "__main__":
    x = np.linspace(-np.pi, 2 * np.pi)
    y = cos(x)
    plt.plot(x,y)
    plt.grid(True)
    plt.show()