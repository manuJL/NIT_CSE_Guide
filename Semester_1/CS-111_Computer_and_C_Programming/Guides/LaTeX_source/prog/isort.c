#include <stdio.h>
int main(void)
{
    int a[] = {40, 20, 10, 90, 60, 70, 80}, n = 7, i, j, k, key;
    for (i = 1; i < n; i++) {
        key = a[i];
        for (j = i - 1; j >= 0 && a[j] > key; j--)
            a[j + 1] = a[j];        /* move the bigger ones right */
        a[j + 1] = key;
        printf("after %d:", key);
        for (k = 0; k < n; k++) printf(" %d", a[k]);
        printf("\n");
    }
    return 0;
}
