#include <stdio.h>
int a, b;                           /* global, as in the pseudo-code */
void byvalue(int x, int y)
{
    y = y + b;  x = b + x;  b = x + b;  a = y;
}
void byref(int *x, int *y)
{
    *y = *y + b;  *x = b + *x;  b = *x + b;  a = *y;
}
int main(void)
{
    a = 2; b = 7; byvalue(a, b); printf("by value:     %d %d\n", a, b);
    a = 2; b = 7; byref(&a, &b); printf("by reference: %d %d\n", a, b);
    return 0;
}
