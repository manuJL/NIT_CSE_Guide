#include <omp.h>
#include <stdio.h>
#define N 1000000
static double a[N];
int main(void) {
    long wrong = 0, right = 0;
    double sum = 0;
    #pragma omp parallel for num_threads(4)
    for (int i = 0; i < N; i++) a[i] = 1.0;            /* safe: own element */
    #pragma omp parallel for num_threads(4)
    for (int i = 0; i < N; i++) wrong++;               /* race condition!   */
    #pragma omp parallel for num_threads(4) reduction(+:right,sum)
    for (int i = 0; i < N; i++) { right++; sum += a[i]; }
    printf("without protection: %s\n", wrong == N ? "correct by luck" : "wrong");
    printf("with reduction: %ld, sum %.0f\n", right, sum);
    return 0;
}
