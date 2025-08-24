# a=1
# while a<=5:
#     print(a)
#     a+=1

# n=int(input("Enter a number: "))
# i=1
# while i<=n:
#     print(f"{n}*{i}={n*i}")
#     i+=1

# for i in range(11):
#     print(i)
# a=range(1,11,2)
# for i in a:
#     print(i)

# a=["apple", "banana", "cherry"]
# for i in a:
#     print(i)
# name="REYA DEBARAJ"
# for i in name:
#     print(i)

# a=(1, 2, 3, 4, 5)
# for i in a:
#     print(i)
# for i in range(80):
#     if i==10:
#         break
#     print(i)

# for i in range(50):
#     if i==20:
#         continue
#     print(i)

# for i in range(10):
#     if i==5:
#         pass  # This will do nothing and continue the loop
# while i < 10:
#     print(i)
    # i += 1   
        
# a={10, 20, 30, 40, 50}
# print(len(a))


# n=int(input("Enter a number: "))
# for i in range(1,11):
#     print(f"{n}*{i}={n*i}")
# l=["apple", "banana", "cherry","chaumin", "chocolate", "coconut", "cucumber"]
# for i in l:
#     if (i.startswith("c")):
#         print(i)


# n=int(input("Enter a number: "))
# i=1
# while i<=n:
#     sum += i
#     i+=1
# print(sum)    
n=int(input("Enter a number: "))
product=1
for i in range(1,n+1):
    product *= i
print(product)