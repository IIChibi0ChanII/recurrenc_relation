def function1(n):
    if(n<=0):
        return
    for i in range(0,n+1):
        print("codingal")
    function1(n//2)
    function1(n//3)

def function2(n):
    if(n<=1):
        return
    print("CODINGAL")
    function2(n-1)

n = 10
function1(n)# prints codingal n amount of time and then halves and 1/3's n into a non-decimal number. and then keeps printing n number of times until n is <= 0.
function2(n)# prints codingal n amount of times and each recurrence lessens n by 1 until n is <= 1. so prints codingal n - 1 amount of times.