#include <stdio.h>

int main()
{
    float area, base1, base2, h;

    printf("inserisci la prima base:");
    scanf("%f", &base1);
    printf("inserisci seconda base:");
    scanf("%f", &base2);
    printf("inserisci altezza:");
    scanf("%f", &h);
    area =((base1+base2)*h)/2;

    printf("Area del trapezio: %.2f\n", area);
}