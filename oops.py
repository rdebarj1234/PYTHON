# # # class Dog:
# # #     def __init__(self, name):
# # #         self.name = name

# # #     def bark(self):
# # #         return f"{self.name} says Woof!"
# # # d1=Dog("Buddy") 
# # # d1.bark()  # Output: "Buddy says Woof!"   


# # # class Dog:
# # #     x=5
# # # p1=Dog()
# # # print(p1.x)    


# # class Person:
# #     def __init__(self, name, age):
# #         self.name = name
# #         self.age = age

# #     def introduce(self):
# #         return f"Hello, my name is {self.name} and I am {self.age} years old."
    

# # p=Person("Alice", 30)
# # p.introduce()  # Output: "Hello, my name is Alice and I am 30 years old."    


# # class Person:
# #     def __init__(self,name,age):
# #         self.name=name
# #         self.age=age
# #     def introduce(self):
# #         print(f"name={self.name} ang is {self.age}")
# # class Student(Person):
# #     def __init__(self,name,age):
        
# #     def show(self):
# #         print(f"name={self.name} age={self.age}")
        
        
# # p=Person("devraj",34)
# # p.introduce()
# # s=Student("Pintu",24)
# # s.introduce()


# # class Bank:
# #     def __init__(self, initial_balance):
# #         self.__balance = initial_balance
       

# #     def deposit(self, amount):
# #         if amount > 0:
# #             self.__balance = self.__balance + amount  # use self.__balance
# #             print(f"Deposited amount {amount} and total balance is {self.__balance}")
# #         else:
# #             print("Deposit amount must be positive")


# # b = Bank(1000)
# # b.deposit(2000)


# # class Person:
# #     def __init__(self, name, age):
# #         self.name = name
# #         self.age = age

# #     def introduce(self):
# #         print(f"name={self.name} and age is {self.age}")

# # class Student(Person):
# #     def __init__(self, name, age):
# #         super().__init__(name, age)  # Call parent constructor

# #     def show(self):
# #         print(f"name={self.name} age={self.age}")


# p = Person("devraj", 34)


# s = Student("Pintu", 24)
# s.introduce()
# s.show()





# from abc import ABC,abstractmethod
# # abstractmethod
# class Greet(ABC):
#     @abstractmethod
#     def say_hello(self):
#         pass # abstract method
# class English(Greet):
#     def say(self):
#         return "Hello !"
# g=English()
# print(g.say())
        
    


        
        