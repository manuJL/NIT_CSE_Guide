#include <stdio.h>
int main(void)
{
    int i;
    for (i = 1; i <= 5; i++) printf("%d ", i);
    printf("(for)\n");
    i = 1;
    while (i <= 5) { printf("%d ", i); i++; }
    printf("(while)\n");
    i = 1;
    do { printf("%d ", i); i++; } while (i <= 5);
    printf("(do-while)\n");
    i = 10;
    while (i < 5) printf("while: never printed\n");
    do printf("do-while: printed once\n"); while (i < 5);
    for (i = 1; i <= 10; i++) {
        if (i == 3) continue;       /* skip the rest of this round */
        if (i == 6) break;          /* leave the loop */
        printf("%d ", i);
    }
    printf("(continue at 3, break at 6)\n");
    return 0;
}
