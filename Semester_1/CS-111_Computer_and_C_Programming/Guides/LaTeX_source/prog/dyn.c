#include <stdio.h>
#include <stdlib.h>
int main(void)
{
    int n, i, found = 0, max = 0, *a;
    printf("How many numbers? ");
    scanf("%d", &n);
    a = (int *)malloc(n * sizeof(int));
    if (a == NULL) {
        printf("No memory\n");
        return 1;
    }
    for (i = 0; i < n; i++)
        scanf("%d", &a[i]);
    for (i = 0; i < n; i++)
        if (a[i] % 2 != 0 && (!found || a[i] > max)) {
            max = a[i];
            found = 1;
        }
    if (found) printf("\nLargest odd number = %d\n", max);
    else       printf("\nNo odd number\n");
    free(a);
    return 0;
}
