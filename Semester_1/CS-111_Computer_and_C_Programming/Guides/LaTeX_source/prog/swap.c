#include <stdio.h>
void swapv(int a, int b)            /* call by value: copies */
{
    int t = a; a = b; b = t;
}
void swapr(int *a, int *b)          /* call by reference: addresses */
{
    int t = *a; *a = *b; *b = t;
}
int main(void)
{
    int x = 5, y = 9;
    swapv(x, y);
    printf("after swapv: x = %d, y = %d\n", x, y);
    swapr(&x, &y);
    printf("after swapr: x = %d, y = %d\n", x, y);
    return 0;
}
