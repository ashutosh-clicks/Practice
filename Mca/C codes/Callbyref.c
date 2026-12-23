//call-by-ref.c
#include<stdio.h>
void swap(double*,double*);   //function prototype
int main()
{
double a,b;
printf("Enter two numeric values:");
scanf("%lf%lf",&a,&b);
printf("\n values before swap\n");
printf("a=%lf\t b=%lf", a,b);
swap(&a,&b);
printf("\n values after swap\n");
printf("a=%lf\t b=%lf", a,b);
return 0;
}
void swap(double *x,double *y)     //function declration by formal arguments
{
double temp;
temp=*x;
*x=*y;
*y=temp;
printf("\n values after swap inside function:\n");
printf("a=%lf\t b=%lf", *x,*y);
}