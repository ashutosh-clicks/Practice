// Average 2of n numbers entered by the user:



#include <stdio.h>
int main() 
{
float x[10],s=0;
    int i,n;
    printf("Enter no of elements:\n");
    scanf("%d",&n);
    printf("Enter %d nos to calculate average:\n",n);
    for(int i=0;i<n;i++)
        {
            scanf("%f",&x[i]);
            s=s+x[i];
        }
    printf("average=%f",s/n);
    return 0;
}