#include <stdio.h>
#define SQUARE(x) ((x) * (x))
#define BAD(x) x * x
#define EVENODD(n)                  \
    do {                            \
        if ((n) % 2 == 0)           \
            printf("%d is even\n", (n)); \
        else                        \
            printf("%d is odd\n", (n));  \
    } while (0)
#define DEBUG
int main(void)
{
    printf("%d %d\n", SQUARE(2 + 3), BAD(2 + 3));
    EVENODD(7);
    EVENODD(10);
#ifdef DEBUG
    printf("debug line is compiled\n");
#endif
    return 0;
}
