#include <stdio.h>              /* 1: header file for printf and scanf */
#define RATE 0.18               /* 2: a symbolic constant */
int main(void)                  /* 3: every program starts in main */
{
    float price, total;         /* 4: declarations */
    scanf("%f", &price);        /* 5: input; note the & */
    total = price + RATE * price;       /* 6: calculation */
    printf("Total = %.2f\n", total);    /* 7: output */
    return 0;                   /* 8: 0 means "all went well" */
}
