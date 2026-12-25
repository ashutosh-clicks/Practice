//goto statement

#include<stdio.h>
int main()
{
int i,n;
printf("enter range:");
scanf("%d",&n);
for(i=0;i<=n;i=i+1)
{
if(i%2==0)
{
goto even;
}
else
{
goto odd;
}
even:
printf("%d is even\n",i);
continue;
odd:
printf("%d is odd\n",i);
continue;
}
return 0;
}