#include <stdio.h>
int main(void)
{
    float u = 3.5;
    int v, w, x, y, i = 0, j = 1, k = 2, l;
    v = (int)(u + 0.5);
    w = (int)u + 0.5;
    x = (int)((int)u + 0.5);
    y = (u + (int)0.5);
    printf("%d %d %d %d\n", v, w, x, y);
    l = ++i && --j || ++k;
    printf("%d %d %d %d\n", i, j, k, l);
    for (i = 0; i < 20; i++) {
        switch (i) {
        case 0:  i += 5;
        case 1:  i += 2;
        case 2:  i += 5;
        default: i += 4; break;
        }
        printf("%d,", i);
    }
    printf("\n");
    return 0;
}
