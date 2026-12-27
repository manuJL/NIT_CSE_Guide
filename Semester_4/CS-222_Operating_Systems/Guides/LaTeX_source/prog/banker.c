#include <stdio.h>
#define P 5
#define R 3
int main(void) {
    int alloc[P][R] = {{0,1,0},{2,0,0},{3,0,2},{2,1,1},{0,0,2}};
    int max[P][R]   = {{7,5,3},{3,2,2},{9,0,2},{2,2,2},{4,3,3}};
    int work[R]     = {3,3,2};             /* work starts as Available */
    int finish[P]   = {0}, done = 0, progress = 1;
    while (progress) {
        progress = 0;
        for (int p = 0; p < P; p++) {
            if (finish[p]) continue;
            int ok = 1;
            for (int r = 0; r < R; r++)
                if (max[p][r] - alloc[p][r] > work[r]) ok = 0;   /* Need > Work */
            if (ok) {
                for (int r = 0; r < R; r++) work[r] += alloc[p][r];
                finish[p] = 1; done++; progress = 1;
                printf("P%d finishes, work = (%d,%d,%d)\n", p, work[0], work[1], work[2]);
            }
        }
    }
    puts(done == P ? "SAFE" : "NOT SAFE");
    return 0;
}
