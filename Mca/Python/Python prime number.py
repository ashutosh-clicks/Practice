def prime(n):
    i=2
    cnt=0
    while (i<n):
       if(n%i==0):
          cnt=cnt+1
        i=i+1
       if cnt>0:
          print("%d is not a prime number" %n)
       else:
          print("%d is a prime number" %n)
prime(7)
