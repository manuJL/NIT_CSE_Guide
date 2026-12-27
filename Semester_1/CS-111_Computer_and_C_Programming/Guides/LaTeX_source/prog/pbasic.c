#include <stdio.h>
int main(void)
{
    int x = 25, *p, a[4] = {10, 20, 30, 40}, *q = a;
    p = &x;                         /* p holds the address of x */
    *p = 30;                        /* change x through p */
    printf("x = %d, *p = %d\n", x, *p);
    printf("a[2] = %d, *(a+2) = %d, *(q+2) = %d\n", a[2], *(a+2), *(q+2));
    q++;                            /* one int further, not one byte */
    printf("*q = %d, q - a = %d\n", *q, (int)(q - a));
    return 0;
}
