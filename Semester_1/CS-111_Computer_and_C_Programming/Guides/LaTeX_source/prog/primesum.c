#include <stdio.h>
int isprime(int n)
{
    int i;
    if (n < 2) return 0;
    for (i = 2; i * i <= n; i++)
        if (n % i == 0) return 0;
    return 1;
}
int primesum(int lo, int hi)
{
    int i, sum = 0;
    for (i = lo; i <= hi; i++)
        if (isprime(i)) sum += i;
    return sum;                     /* give the sum back */
}
int main(void)
{
    int a, b;
    printf("Two numbers: ");
    scanf("%d %d", &a, &b);
    printf("Sum of primes = %d\n", primesum(a, b));
    return 0;
}
