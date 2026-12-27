#include <stdio.h>
void loop(int n)                    /* (i) without recursion */
{
    int bit[32], i = 0;
    do {
        bit[i++] = n % 2;
        n = n / 2;
    } while (n > 0);
    while (i > 0)                   /* print backwards */
        printf("%d", bit[--i]);
}
void rec(int n)                     /* (ii) with recursion */
{
    if (n > 1)
        rec(n / 2);                 /* first the front part */
    printf("%d", n % 2);            /* then the last bit */
}
int main(void)
{
    int n;
    printf("Number: ");
    scanf("%d", &n);
    loop(n); printf("\n");
    rec(n);  printf("\n");
    return 0;
}
