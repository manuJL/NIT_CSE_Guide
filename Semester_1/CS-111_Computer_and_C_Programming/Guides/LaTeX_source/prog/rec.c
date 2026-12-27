#include <stdio.h>
int F(int n)                        /* 1 + 4 + 9 + ... + n*n */
{
    if (n == 1) return 1;
    return n * n + F(n - 1);
}
void upto(int n)                    /* 1 to n without a loop */
{
    if (n == 0) return;
    upto(n - 1);
    printf("%d ", n);
}
void reverse(const char *s)         /* a string backwards */
{
    if (*s == '\0') return;
    reverse(s + 1);
    putchar(*s);
}
int main(void)
{
    printf("F(4) = %d\n", F(4));
    upto(10);                       /* the question wants upto(100) */
    printf("\n");
    reverse("Hamirpur");
    printf("\n");
    return 0;
}
