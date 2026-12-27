#include <stdio.h>
int main(void)
{
    int n, i, prime = 1;
    printf("Number: ");
    scanf("%d", &n);
    if (n < 2)
        prime = 0;
    for (i = 2; i * i <= n; i++)
        if (n % i == 0) {
            prime = 0;
            break;
        }
    printf("%d is %s\n", n, prime ? "prime" : "not prime");
    return 0;
}
