#include<stdio.h>
#include<stdlib.h>
#include<math.h>
double pow(double x,double exp);
int main ()
{
int n;
double sum_x=0,sum_y=0,sum_xy=0,sum_x2=0;
double m,c,denominator;
//1.Input the number of data points
printf("Enter the no of data points:");
if(scanf("%d",&n)!=1||n<=1)
{
printf("Error: Linear regression requires at least 2 data points.\n");
return 1;
}
//double x[n],y[n];
double *x=malloc(n*sizeof(double));
double *y=malloc(n*sizeof(double));

//2. Input the dataset
printf("Enter the x and y values(seperated by a space)for each point:\n");
for(int i=0;i<n;i++)
{
scanf("%lf%lf",&x[i],&y[i]);
sum_x=sum_x + x[i];
sum_y=sum_y + y[i];
}
for(int i=0;i<n;i++)
{
sum_xy=sum_xy + ((x[i]-sum_x/n)*(y[i]-sum_y/n));
sum_x2=sum_x2 + pow((x[i]-sum_x/n),2);
}

//5. Compute slope (m) and intercept (c)
m=sum_xy/sum_x2;
c=(sum_y/n)-m*(sum_x/n);

//6. Print the result
printf("\n--- Regression Results ---\n");
printf("Slope(m):%.4lf\n",m);
printf("Intercept(c):%.4lf\n",c);
printf("Line Equation: y=%.4lfx+%.4lf\n",m,c);
for(int i=0;i<n;i++)
{
printf("\n Predicted value of y for x=%f is %f and actual y=%f\n",x[i],(m*x[i]+c),y[i]);
}
free(x);
free(y);
return 0;
}

