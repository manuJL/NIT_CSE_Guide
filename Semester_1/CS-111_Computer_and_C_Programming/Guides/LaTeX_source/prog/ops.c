#include <stdio.h>
int main(void)
{
    int a = 10, b = 4, i = 5, x, y;
    printf("arithmetic: %d %d %d %d %d\n", a+b, a-b, a*b, a/b, a%b);
    printf("relational: %d %d %d\n", a > b, a == b, a != b);
    printf("logical:    %d %d %d\n", a && b, a || 0, !a);
    printf("bitwise:    %d %d %d %d %d\n", a&b, a|b, a^b, a<<1, a>>1);
    x = i++;                    /* use first, then add */
    y = ++i;                    /* add first, then use */
    printf("x = %d, y = %d, i = %d\n", x, y, i);
    a += 3;                     /* a = a + 3 */
    printf("a = %d, bigger = %d\n", a, (a > b) ? a : b);
    return 0;
}
