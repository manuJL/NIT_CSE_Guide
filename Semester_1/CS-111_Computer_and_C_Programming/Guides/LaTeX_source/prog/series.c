#include <stdio.h>
int main(void)
{
    int n, k;
    double s = 0;
    printf("n: ");
    scanf("%d", &n);
    for (k = 2; k <= n; k = k + 2)
        s = s + 1.0 / k;            /* 1.0, not 1 */
    printf("S = %.4f\n", s);
    return 0;
}
