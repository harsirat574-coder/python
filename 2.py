# a=int(input("enter"))
# b=int(input("enter"))
# if  b==0:
#     print("this not ")
# elif a/b==0:
#  print("the value is zero")
# else:
#     print( "the value is not  zero",a/b)

a=input("enter the no")
sum=0
for i in a:
    sum=sum+int(i)**3
if(sum==int(a)):
    print("armstorm no")
else:
    print("it is not")