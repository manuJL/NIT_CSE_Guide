#include <stdio.h>
int main(void)
{
    float basic, da, hra, conv, gross;
    printf("Basic salary: ");
    scanf("%f", &basic);
    if (basic >= 5000) {
        da = 1.10 * basic;  hra = 0.20 * basic;  conv = 500;
    } else if (basic >= 3000) {
        da = 1.00 * basic;  hra = 0.15 * basic;  conv = 400;
    } else {
        da = 0.90 * basic;  hra = 0.10 * basic;  conv = 300;
    }
    gross = basic + da + hra + conv;
    printf("Gross salary = %.2f\n", gross);
    return 0;
}
