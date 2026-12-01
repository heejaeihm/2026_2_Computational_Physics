# class Animal:
#     def __init__(self,name,sound):
#         self.name=name
#         self.sound=sound

#     def make_sound(self):
#         print("{0} makes a {1} sound".format(self.name, self.sound))

# class Dog(Animal):
#     def __init__(self, name, sound, breed):
#         Animal.__init__(self,name,sound)
#         # super().__init__(name, "bark")
#         self.sound=sound
#         self.breed=breed

#     def info(self):
#         print("{0} is a {1} and it barks.".format(self.name, self.breed))

# class Cat(Animal):
#     def __init__(self, name, sound, color):
#         Animal.__init__(self,name,sound)
#         self.sound=sound
#         self.color=color

#     def info(self):
#         print(f"{self.name} is a {self.color} cat and it meows.")

# dog = Dog('buddy','bark','Golden Retriever')
# cat = Cat('whiskers','meow','black')

# dog.make_sound()
# dog.info()
# cat.make_sound()
# cat.info()


while True:
    print('나누기 전용 계산기입니다.')
    num1 = int(input('첫 번째 수 : '))
    input1 = input('첫 번째 수 : ')
    if input1 == 'end':
        break

    num2 = int(input('두 번째 수 : '))
    input2 = input('두 번째 수 : ')
    if input2 == 'end':
        break

    print('{0}/{1}={2}'.format(num1,num2,int(num1/num2)))
    if input() == 'end':
        break