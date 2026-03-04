#include <stdio.h>

int main()
{
    float area;
    float perimetro;
    float lungo;
    float corto;

    printf("inserisci lato lungo:");
    scanf("%f", &lungo);
    printf("inserisci lato corto:");
    scanf("%f", &corto);
    area = lungo*corto;
    perimetro = (lungo*corto)*2;

    printf("Area del rettangolo: %.2f\n", area);
    printf("Perimetro del rettangolo: %.2f\n", perimetro);
}