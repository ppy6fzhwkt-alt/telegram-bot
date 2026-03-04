#include <stdio.h>

int main() {
    printf("Dimensione del puntatore: %zu byte\n", sizeof(void*));
    printf("Architettura: %d-bit\n", (int)(sizeof(void*) * 8));
    
    #if defined(__x86_64__) || defined(_M_X64)
        printf("Architettura rilevata: x86_64 (64-bit)\n");
    #elif defined(__i386) || defined(_M_IX86)
        printf("Architettura rilevata: x86 (32-bit)\n");
    #elif defined(__aarch64__) || defined(_M_ARM64)
        printf("Architettura rilevata: ARM64 (64-bit)\n");
    #elif defined(__arm__) || defined(_M_ARM)
        printf("Architettura rilevata: ARM (32-bit)\n");
    #else
        printf("Architettura non riconosciuta\n");
    #endif
    
    return 0;
}
