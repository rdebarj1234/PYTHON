# print("Hello Wolrd")
def my_fun(s):
    l=list(s)
  
    for i in range(len(l)):
        if i%2==0:
           l[i]= l[i].upper()

    print("".join(l))
   




name="Praksha BaBu"    
my_fun(name)


