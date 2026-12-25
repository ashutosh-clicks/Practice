#include<stdio.h>
int isprime(int);
int main()
{
int r1,r2;
int r;
printf("Enter a range r1 and r2 of numbers to check prime or not:");
scanf("%d%d", &r1,&r2);
for(int i=r1;i<=r2;i++)
{
r=isprime(i);
if(r==0)
{
printf("\n %d is a prime number",i);
}
else if(r>0)
{
printf("\n %d is not a prime number",i);

}
else
{
printf("\n wrong input please enter valid integer number",i);
}
}
return 0;
}
int isprime(int x)
{
int cnt=0;
for(int i=2;i<x;i++)
{
if(x%i==0)
{
cnt=cnt+1;

}
}
return cnt;
}