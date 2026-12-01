# # 8.1 표준입출력, 출력포맷
# print('python','java',sep=' , ', end='? ')
# print('무엇이 더 재미있을까요?')

# import sys
# print('python','java', file=sys.stdout)     # standard output
# print('python1','java1', file=sys.stderr)   # standard error (에러메시지)

# print('계산결과 : 10', file=sys.stdout)
# print('Warning : 데이터가 부족합니다.', file=sys.stderr)

# import sys
# print('이것은 stdout 출력입니다.', file=sys.stdout)
# print('이것은 stderr 출력입니다.', file=sys.stderr)

# # python 260917.py > result.txt 입력하면 stdout는 result.txt로 가고 err만 표시


# # 시험성적
# scores = {'수학':0, '영어':50, '코딩':100}
# for subject, score in scores.items():
#     print(subject, score)
#     print(subject.ljust(8),str(score).rjust(4), sep=':')
#                 # 왼쪽으로부터 8칸 띄고 정렬

# # 대기순번표
# for num in range (1,21):
#     print('대기번호 : ' + str(num).zfill(3))    # 3자리 채움 001 002

# answer = input('아무 값이나 입력하세요 : ')
# print(type(answer))
# print('입력하신 값은 ' + answer + '입니다.')



# # 8.3 파일입출력
# score_file = open('score.txt', 'w', encoding = 'utf8')
# print('수학 : 0', file=score_file)
# print('영어 : 50', file=score_file)
# score_file.close()

# score_file = open('score.txt', 'w', encoding = 'utf8')
# score_file.write('과학 : 80')
# score_file.write('\n코딩 : 100')
# score_file.close()

# score_file = open('score.txt', 'r', encoding='utf8')
# print(score_file.read())
# score_file.close()          # 터미널에 과학80 코딩100

# score_file = open('score.txt', 'r', encoding='utf8')
# print(score_file.readline(), end='')
# print(score_file.readline(), end='')
# print(score_file.readline())
# print(score_file.readline())
# score_file.close()          # 터미널에 과학80 코딩100 빈줄1

# score_file = open('score.txt', 'r', encoding='utf8')
# while True:
#     line = score_file.readline()
#     if not line:
#         break
#     print(line, end='')
# score_file.close()

# score_file = open('score.txt', 'r', encoding='utf8')
# lines = score_file.readlines()  #list형태로 저장
# for line in lines:
#     print(line)
# score_file.close()



# 9.1 클래스
class Student:
    def __init__(self,name,age,location):
        self.name = name
        self.age = age
        self.location = location

    def __str__(self):
        return 'Name: {0}, Age: {1}, Location: {2}'.format(self.name, self.age, self.location)

class Classroom:
    def __init__(self, *students_info):
        self.students = []
        for info in students_info:
            self.add_student(*info)

    def add_student(self,name,age,location):
        student = Student(name,age,location)
        self.students.append(student)

    def list_students(self):
        for student in self.students:
            print(student)

classroom1 = Classroom(('이상욱', 47, '서울'), ('임희재', 24, '서울'))
classroom1.list_students()
classroom2 = Classroom(('홍길동', 17, '부산'), ('최민수', 30, '광주'))
classroom2.list_students()