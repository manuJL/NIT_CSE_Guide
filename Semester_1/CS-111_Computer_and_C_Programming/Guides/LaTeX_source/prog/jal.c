#include <stdio.h>
void foo(int *a, int b, int *c, int d)
{
    *a = *a * 3;  b = b * 3;  *c = *c * 3;  d = d * 3;
}
int main(void)
{
    int a = 3, b = 6, c = 2, d = 4;
    foo(&a, b--, &c, d + 2);
    printf("%d,%d,%d,%d\n", a, b, c, d);
    return 0;
}
