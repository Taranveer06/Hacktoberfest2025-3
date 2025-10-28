def solve(a):
    s=0
    while a>0:
        s+=a%10
        a=a//10
    return s 
n=int(input())
while n>0:
    if solve(n)%4==0:
        print(n)
        break
    else:
        n+=1
