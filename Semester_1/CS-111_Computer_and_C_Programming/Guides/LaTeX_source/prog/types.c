#include <stdio.h>
int main(void)
{
    int a = 7, b = 2;
    char c = 'A';
    printf("char %d, int %d, float %d, double %d bytes\n",
           (int)sizeof(char), (int)sizeof(int),
           (int)sizeof(float), (int)sizeof(double));
    printf("7/2 = %d, 7%%2 = %d\n", a / b, a % b);
    printf("7/2.0 = %f\n", a / 2.0);         /* int becomes double */
    printf("(float)7/2 = %.2f\n", (float)a / b);   /* cast */
    printf("(float)(7/2) = %.2f\n", (float)(a / b)); /* too late */
    printf("'A' + 1 = %d, as a character %c\n", c + 1, c + 1);
    int n = 3.99;                            /* decimals are cut off */
    printf("int n = 3.99 gives %d\n", n);
    return 0;
}
