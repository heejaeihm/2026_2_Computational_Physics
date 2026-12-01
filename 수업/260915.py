# #리스트
# sbw1=10
# sbw2=20
# sbw3=30
# sbw = [10,20,30]
# print(sbw)

# sbw = ['유','조','박']
# print(sbw)
# print(sbw.index('조'))  #조가 몇 번째 칸에 타고 있는가

# sbw.append('하')    #맨뒤에 삽입
# print(sbw)

# sbw.insert(1,'정')  #num번째(0부터 시작)에 삽입
# print(sbw)

# sbw.pop(2)  #num번째 제거
# print(sbw)



# # 5.2 딕셔너리
# cbn = {3:'유', 100:'태'}
# print(cbn[3])
# print(cbn[100])
# print(cbn.get(3))
# # print(cbn[5])     #에러
# print(cbn.get(5))   #None

# cbn = {'a3':'유', 'b100':'태'}
# print(cbn['a3'])
# print(cbn['b100'])

# print(cbn)
# cbn['a3']='김'
# cbn['c20']='조'
# print(cbn)



# # 5.4 세트 (집합) - 중복안됨, 순서없음
# my_set = {1,2,3,3,3}
# print(my_set)   #{1,2,3}

# jv = {'유', '태', '양'}
# pyth = set(['유','박'])

# # 교집합
# print(jv & pyth)
# print(jv.intersection(pyth))

# # 합집합
# print(jv | pyth)
# print(jv.union(pyth))

# # 차집합
# print(jv - pyth)
# print(jv.difference(pyth))

# pyth.add('태')
# print(pyth)
# jv.remove('태')
# print(jv)



# # 5.5 자료구조의 변경
# menu = {'커피','우유','주스'}
# print(menu, type(menu))     #type(menu):자료형 <class: 'set'>

# menu = list(menu)
# print(menu, type(menu))

# menu = tuple(menu)
# print(menu, type(menu))

# menu = set(menu)
# print(menu, type(menu))



# # 6.1 if 조건문
# weather = input('오늘 날씨는 어때요?')
# if weather == '비' or weather == '눈':
#     print('우산을 챙기세요.')
# elif weather == '미세먼지':
#     print('마스크를 챙기세요.')
# else:
#     print('화창해요.')

# temp = int(input('기온은 어때요?'))
# if 30 <= temp:
#     print('너무 더워요. 나가지 마세요.')
# elif 10 <= temp and temp < 30:
#     print('괜찮은 날씨예요.')
# elif 0 <= temp <= 10:
#     print('외투를 챙기세요.')
# else:
#     print('너무 추워요. 나가지 마세요.')



# # 6.2 for 반복문
# print('대기번호 : 1')
# print('대기번호 : 2')
# print('대기번호 : 3')
# print('대기번호 : 4')

# for waiting_no in [1,2,3,4]:
#     print('대기번호 : {0}'.format(waiting_no))
#     #{0}:placeholder .format()의 (상자)속 숫자를 {0} 자리에 집어넣음

# for waiting_no in range(5): #0,1,2,3,4 = range(0,5)
#     print('대기번호 : {0}'.format(waiting_no))

# starbucks = ['나타샤','옐레나']
# for customer in starbucks:
#     print('{0} 님, 커피가 준비되었습니다.'.format(customer))



# # 6.3 while, continue & break
# # 5번 불러서 안 오면 커피를 버린다
# customer = '옐레나'
# index = 5
# while index >= 1:
#     print('{0} 님, 커피가 준비되었습니다. {1}번 남았어요.'.format(customer, index))
#     index -= 1  # index = index - 1
#     if index == 0:
#         print('커피는 폐기처분 되었습니다.')

# customer = '나타샤'
# index = 1
# while True:
#     print('{0} 님, 커피가 준비되었습니다. 호출 {1}회'.format(customer, index))
#     index += 1  # index = index + 1
# # 무한루프
#     if index > 5:
#         break

# customer = '나타샤'
# person = 'unknown'
# while person != customer:   # person=customer 일 때까지 반복
#     print('{0} 님, 커피가 준비되었습니다.'.format(customer))
#     person = input('이름이 어떻게 되세요?')

#     if person == customer:
#         print('주문하신 커피 나왔습니다. 안녕히 가세요.')
#     else:
#         print('잠시만 기다려주세요.')



# # 7.1 함수, 7.2 전달값과 반환값

# def open_account():
#     print('새로운 계좌가 생성되었습니다.')

# def deposit(balance, money):    #입금
#     print('입금이 완료되었습니다. 잔액은 {0} 원입니다.'.format(balance+money))
#     return balance + money

# def withdraw(balance, money):   #출금
#     if balance >= money:    #잔액>출금액
#         print('출금이 완료되었습니다. 잔액은 {0} 원입니다.'.format(balance-money))
#         return balance - money
#     else:
#         print('출금이 실패하였습니다. 잔액은 {0} 원입니다.'.format(balance))
#         return balance

# def withdraw_night(balance, money):     #저녁에 출금
#     commission = 100    # 수수료 100원
#     if balance >=  money + commission:  # 잔액 > 출금액+수수료
#         print('출금이 완료되었습니다. 수수료는 {0} 원, 잔액은 {0} 원입니다.'.format(commission, balance-money-commission))
#         return commission, balance-money-commission
#     else:
#         print('출금이 실패하였습니다. 잔액은 {0} 원입니다.'.format(balance))
#         return balance

# balance = 0
# balance = deposit(balance, 1000)
# balance = withdraw(balance, 2000)
# balance = withdraw(balance, 500)
# balance = withdraw_night(balance, 500)



# # 7.5 기본값, 키워드값, 가변인자
# def profile(name, age, lang1, lang2, lang3, lang4, lang5):
#     print('이름 : {0}\t나이 : {1}\t'.format(name, age), end=' ')
#     print(lang1, lang2, lang3, lang4, lang5)

# profile('유재석', 20, 'python', 'Java', 'C', 'C++', 'C#')
# profile('김태호', 25, 'Kotlin', 'Swift', '','','')

# def profile(name, age, *language):
#     print('이름 : {0}\t나이 : {1}\t'.format(name, age), end=' ')
#     for lang in language:
#         print(lang, end=' ')
#     print()

# profile('유재석', 20, 'python', 'Java', 'C', 'C++', 'C#', 'Javascript')
# profile('김태호', 25, 'Kotlin', 'Swift')



# # 7.6 지역변수와 전역변수
# gun = 10

# def checkpoint(soldiers):
#     gun = 20
#     gun = gun - soldiers
#     print('[함수 내] 남은 총 : {0}'.format(gun))
#     return gun

# print('전체 총 : {0}'.format(gun))   # 10
# checkpoint(2)                       # 18
# print('남은 총 : {0}'.format(gun))   # 10

# gun = checkpoint(2)
# print('남은 총 : {0}'.format(gun))  # None (return gun 없으므로)

# gun = 10

# def checkpoint(soldiers):
#     global gun
#     gun = gun - soldiers
#     print('[함수 내] 남은 총 : {0}'.format(gun))
#     # global 값을 받아왔으므로 return 필요없음

# def checkpoint_ret(gun, soldiers):
#     gun = gun - soldiers
#     print('[함수 내] 남은 총 : {0}'.format(gun))
#     return gun

# print('전체 총 : {0}'.format(gun))
# gun = checkpoint_ret(gun,2)
# print('남은 총 : {0}'.format(gun))