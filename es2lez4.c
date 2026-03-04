#include <stdio.h>
//Determinare se un numero è pari//
int main()
{
int a;
int moduloa;

printf("inserisci un valore:");
scanf("%d", &a);

moduloa=a%2;

if (moduloa==0)
printf("il numero è pari");
else
printf("il numero è dispari");

return 0;
}