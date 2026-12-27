#include <stdio.h>
int main(void)
{
    int i, marks, pass = 0, fail = 0;
    for (i = 1; i <= 10; i++) {
        scanf("%d", &marks);
        if (marks > 50) pass++;
        else fail++;
    }
    printf("Pass %d, fail %d\n", pass, fail);
    return 0;
}
