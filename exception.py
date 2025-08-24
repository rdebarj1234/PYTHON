# try:
#     print(10%0)
# except Exception as e:
#     print(f"An error occurred: {e}")
# finally:
#     print("this is the finally block")   




# a=int(input("Enter a number: "))
# b=int(input("Enter another number: "))
# try:
#     c=a/b
#     print(c)
# except ZeroDivisionError as e:
#     print(f"eeror:{e}")    


#nested try-excpt block

try:
    a=int(input("Enter a number: "))
    b=int(input("Enter another number: "))
    try:
        c=a/b
        print(c)
    except ZeroDivisionError as e:
        print(f"Error: {e}")
except ValueError as e:
    print(f"Invalid input: {e}") 