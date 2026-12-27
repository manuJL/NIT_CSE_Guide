#include <stdio.h>
int main(void)
{
    long n;
    int sum = 0;
    printf("Five-digit number: ");
    scanf("%ld", &n);
    while (n > 0) {
        sum = sum + n % 10;
        n = n / 10;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
