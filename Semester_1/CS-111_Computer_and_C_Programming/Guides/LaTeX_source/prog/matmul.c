#include <stdio.h>
#define MAX 10
int main(void)
{
    int a[MAX][MAX], b[MAX][MAX], c[MAX][MAX];
    int m, n, p, q, i, j, k;
    scanf("%d %d", &m, &n);
    for (i = 0; i < m; i++)
        for (j = 0; j < n; j++) scanf("%d", &a[i][j]);
    scanf("%d %d", &p, &q);
    for (i = 0; i < p; i++)
        for (j = 0; j < q; j++) scanf("%d", &b[i][j]);
    if (n != p) {
        printf("Cannot multiply\n");
        return 0;
    }
    for (i = 0; i < m; i++)
        for (j = 0; j < q; j++) {
            c[i][j] = 0;
            for (k = 0; k < n; k++)
                c[i][j] += a[i][k] * b[k][j];
        }
    for (i = 0; i < m; i++) {
        for (j = 0; j < q; j++) printf("%5d", c[i][j]);
        printf("\n");
    }
    return 0;
}
