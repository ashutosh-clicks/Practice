#include<stdio.h>
int main()
{
int x;
int *p;
x=10;
p=&x;
printf("%d is stored at %p",x,p);
printf("%d is using pointer %d",x,*p);
return 0;
}