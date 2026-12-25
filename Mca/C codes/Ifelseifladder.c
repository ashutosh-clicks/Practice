//IF ELSE IF LADDER

#include<stdio.h>

int main (){
int a,b,c;
printf("Enter 3 elements:");
scanf("%d%d%d",&a,&b,&c);

if(a>b && a>c){
printf("%d is bigger",a);
}

else if(b>c && b>a){
printf("%d is bigger",b);
}
else{
printf("%d is bigger",c);
}

return 0;
}


