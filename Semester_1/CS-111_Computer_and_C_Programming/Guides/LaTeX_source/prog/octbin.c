#include <stdio.h>
int main(void)
{
    char s[20];
    int i, d;
    scanf("%19s", s);
    for (i = 0; s[i] != '\0'; i++) {
        d = s[i] - '0';             /* one octal digit = three bits */
        printf("%d%d%d ", d / 4, d / 2 % 2, d % 2);
    }
    printf("\n");
    return 0;
}
