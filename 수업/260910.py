# 숫자 문자열, boolean
print('hello world')
print(10)
print(3>5)

animal = "고양이"
name = '해피'
age = 4
hobby = '낮잠'
is_adult = age >= 3

print('우리집 ' + animal + '의 이름은 ' + name + '입니다.')
print(name + '는 ' + str(age) + '살이며, ' + hobby + '을 좋아합니다.')
print(name + '는 어른일까요? ' + str(is_adult))


# 간단한 수식, 숫자처리함수
print(2**3)     # 2의 3제곱
print(5%3)      # 5를 3으로 나눈 나머지
print(5//3)     # 5를 3으로 나눈 몫


print(2+3*4)
print((2+3)*4)

number = 2 + 3 * 4  #14
print(number)

number = number +2  #16
print(number)

number += 2     #18
print(number)

number *= 2     #36
print(number)


print(3 == 3)   # 똑같은지 확인하는 연산
print(1 != 3)   # !는 같지 않다 (not) 이므로 True
print(not (1 != 3)) # False

print((3 > 0) and (3 < 5))  # True
print((3 > 0) or (3 < 5))    # 둘 중 하나가 True이므로 True

print(3 < 5 < 4)

print(abs(-5))
print(pow(4, 2))
print(max(4, 12))



# 문자열, 문자열처리

s1 = """나는 소년이고,
파이썬은 쉬워요"""
print(s1)
s2 = '''나는 소년이고,
파이썬은 쉬워요'''
print(s2)


pyth = 'Python is Amazing'

print(pyth.lower())
print(pyth.upper())
print(pyth[0].isupper())  # python의 0번째 글자가 upper인가?
print(len(pyth))
print(pyth.replace("Python", "Sang Wook"))

index = pyth.index("n")
print(index)
index = pyth.index("n", index + 1)  # index+1은 검색을 시작할 위치. 즉 그 다음 n이 몇번째인지
print(index)

print(pyth.find('n'))
print(pyth.find('Java'))  # python에 원하는 값이 없으면 -1
# print(python.index('Java')) # python에 원하는 값이 없으면 오류가 나며 종료

#위에서 종료가 되었으므로 그 아래 명령들은 실행되지 않음

print(pyth.count('n'))    # python에 n이 총 몇 번 나오는가