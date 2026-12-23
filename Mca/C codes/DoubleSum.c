#include<stdio.h>
#include<stdlib.h>
double sum(double*,int size);
int main()
{
int n;
printf("Enter size of data:");
scanf("%d",&n);
double* a = malloc(n*sizeof(double));
printf("\n Enter %d no of elemets in data array:",n);
for(int i=0;i<n;i++)
{
scanf("%lf",&a[i]);
}
printf("\n Sum=%lf average=%lf", sum(a,n),sum(a,n)/n);
free(a);
return 0;
}
double sum(double* x,int n)
{
double r;
r=0;
for(int i=0;i<n;i++)
{
r=r+x[i];
}
return r;
}