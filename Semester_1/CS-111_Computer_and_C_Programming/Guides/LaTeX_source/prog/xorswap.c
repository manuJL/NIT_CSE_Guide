#include <stdio.h>
void swap(int a, int b)
{
    a = a ^ b;
    b = a ^ b;                      /* now b has the old a */
    a = a ^ b;                      /* now a has the old b */
    printf("inside:  %d %d\n", a, b);
}
int add(int a, int b) { return a + b; }
int mul(int a, int b) { return a * b; }
int main(void)
{
    int x = 6, y = 11;
    int (*op)(int, int);            /* a pointer to a function */
    swap(x, y);
    printf("in main: %d %d\n", x, y);
    op = add; printf("%d ", op(x, y));
    op = mul; printf("%d\n", op(x, y));
    return 0;
}
