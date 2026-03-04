#include <stdio.h>

int main()
{
    float area, circonferenza, raggio;
    printf("inserisci il raggio:");
    scanf("%f", &raggio);
    circonferenza = 2*3.14*raggio;
    area = 3.14*raggio*raggio;

    printf("Area del cerchio: %.2f\n", area);
    printf("Perimetro del cerchio: %.2f\n", circonferenza);
}