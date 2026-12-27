#include <stdio.h>
int g = 1;                          /* global: whole file, whole run */
void f(void)
{
    auto int a = 0;                 /* new in every call */
    static int s = 0;               /* made once, keeps its value */
    register int r = 0;             /* like auto, wished in a CPU register */
    a++; s++; r++; g++;
    printf("a = %d, s = %d, r = %d, g = %d\n", a, s, r, g);
}
int main(void)
{
    extern int g;                   /* "g is defined elsewhere" */
    f(); f(); f();
    printf("g in main = %d\n", g);
    return 0;
}
