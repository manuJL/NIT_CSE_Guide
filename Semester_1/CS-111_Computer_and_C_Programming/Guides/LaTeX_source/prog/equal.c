#include <stdio.h>
#define N 10
int same(int a[], int b[], int n)
{
    int i;
    for (i = 0; i < n; i++)
        if (a[i] != b[i])
            return 0;               /* one difference is enough */
    return 1;
}
int main(void)
{
    int a[N], b[N], i;
    printf("10 numbers for A: ");
    for (i = 0; i < N; i++) scanf("%d", &a[i]);
    printf("\n10 numbers for B: ");
    for (i = 0; i < N; i++) scanf("%d", &b[i]);
    printf("\n%s\n", same(a, b, N) ? "true" : "false");
    return 0;
}
