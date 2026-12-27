#include <stdio.h>
int main(void)
{
    double inc, tax;
    printf("Income: ");
    scanf("%lf", &inc);
    if (inc <= 150000)
        tax = 0;
    else if (inc <= 300000)
        tax = 0.10 * (inc - 150000);
    else if (inc <= 500000)
        tax = 0.10 * 150000 + 0.20 * (inc - 300000);
    else
        tax = 0.10 * 150000 + 0.20 * 200000 + 0.30 * (inc - 500000);
    printf("Tax = %.2f\n", tax);
    return 0;
}
