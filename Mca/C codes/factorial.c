#include<stdio.h>
int main ()
{
int n=0,fact =1;
int i = 1;
scanf("%d",&n);


while(i<=n){
    
    fact *= i;
    i++;
}

printf("Fact : %d",fact);

return 0;

}