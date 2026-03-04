#include <stdio.h>

int main()
{
    int a,b,c;
    int Massimo = 0;

    printf("Inserire 3 valori: \n");
    printf("a:");
    scanf("%d",&a);
    printf("b:");
    scanf("%d",&b);
    printf("c:");
    scanf("%d",&c);

    if(a>Massimo)
      Massimo = a;

    if(b>Massimo)
      Massimo = b;

    if(c>Massimo)
      Massimo = c;
    
    printf ("il massimo tra %d, %d e %d è il valore %d\n", a,b,c,Massimo);
    return 0;

}