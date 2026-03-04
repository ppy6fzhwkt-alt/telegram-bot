#include <stdio.h>
#include <math.h>
//Determinare se un numero è intero//
int main()
{
    float valore1;
    float confronto;

    printf("inserisci un valore:");
    scanf("%f", &valore1);

    confronto=floor(valore1);

    if(valore1 == confronto)
        printf("il valore è intero");
    else
        printf("il valore non è intero");



return 0;
}