#include<stdio.h>
int main ()
{
    int n;
    printf("Enter a number between 1-7:\n");
    scanf("%d",&n);
    switch (n)
    {
        case 1:
            printf("Monday");
            break;

        case 2:
            printf("Tuesday");
            break;

        case 3:
            printf("Wednesday");
            break;

        case 4:
            printf("Thursday");
            break;
        
        case 5:
            printf("Friday");
            break;

        case 6:
            printf("Saturday");
            break;

        case 7:
            printf("Sunday");
            break;

        default:
            printf("Invalid number");
    }

    return 0;
}        




// #include<stdio.h>
// int main ()
// {
// int choice,a,b,result;
// printf("Enter 2 numbers:\n");
// scanf("%d%d",&a,&b);
// printf("Choose one option:\n 1.Add\n 2.Subtract\n 3.Multiply\n 4.Divide\n\n);
// printf("Enter your choice:");
// scanf("%d",&choice);
// switch (choice)
// {
// case 1:
// result=a+b;
// printf("Result=%d\n",result);
// break;

// case 2:
// result=a-b;
// printf("Result=%d\n",result);
// break;

// case 3:
// result=a*b;
// printf("Result=%d\n",result);
// break;

// case 4:
// result=a/b;
// printf("Result=%d\n",result);
// break;
       
// default:
//  printf("Invalid input please choose between 1-4");
// }
// return 0;
// }        