#fibonaci ushtrim prof

def fibonacci(n):
    if n<=0:
        return 1
    elif n==1:
        return 1
    else:
        return fibonacci(n-2)+fibonacci(n-1)
i=0    
while i<10:
    print (fibonacci(i))
    i+=1

