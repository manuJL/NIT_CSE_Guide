#include <stdio.h>
int main(void)
{
    int n = 42;
    float f = 3.14159f;
    printf("[%d] [%5d] [%-5d] [%05d]\n", n, n, n, n);
    printf("[%f] [%.2f] [%8.2f]\n", f, f, f);
    printf("[%c] [%s] [%x] [%o]\n", 'A', "text", 255, 255);
    return 0;
}
