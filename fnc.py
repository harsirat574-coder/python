heroes=["thor" ,"spider "]
def count(lists):
    for item in lists:
     print(item)
count(heroes)
def fac(n):
    fact = 1
    for i in range(1, n+1):
        fact = fact * i
    return fact   # value is returned

print(fac(6))   # print receives the returned value