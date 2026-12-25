#include<stdio.h>
int main ()
{
int i,n;
    int count=0;
printf("Enter a no to check if prime:");
scanf("%d",&n);
    i=2;
    while(i<n)
        {
            if(n%i==0)
            {count=count+1;}
            i=i+1;
         }
    if(count>0)
    {printf("\n %d is not a prime number",n);}
    else{printf("\n %d is a prime number",n);}
    return 0;
}