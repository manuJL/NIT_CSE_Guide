#include <stdio.h>
int main(void)
{
    int n, sum;
    scanf("%d", &n);
    while (n > 9) {             /* more than one digit left */
        sum = 0;
        while (n > 0) {
            sum = sum + n % 10; /* take the last digit */
            n = n / 10;         /* cut the last digit off */
        }
        n = sum;
    }
    printf("Single digit = %d\n", n);
    return 0;
}
