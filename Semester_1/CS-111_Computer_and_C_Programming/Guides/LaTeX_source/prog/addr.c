#include <stdio.h>
/* check of the address question: short has 2 bytes here */
int main(void)
{
    static short A[4][5];
    char *b = (char *)A;            /* distances from the start */
#define D(e) (int)(1260 + ((char *)(e) - b))
    printf("A %d, A+2 %d, A[3] %d, A[2]+3 %d\n",
           D(A), D(A + 2), D(A[3]), D(A[2] + 3));
    printf("&A[1] %d, &A[2]+3 %d\n", D(&A[1]), D(&A[2] + 3));
    return 0;
}
