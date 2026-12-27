#include <stdio.h>
struct rect { int x1, y1, x2, y2; };   /* lower left, upper right */
int inside(struct rect a, struct rect b)
{
    return a.x1 >= b.x1 && a.y1 >= b.y1 &&
           a.x2 <= b.x2 && a.y2 <= b.y2;
}
int main(void)
{
    struct rect big = {0, 0, 10, 8}, r = {2, 1, 5, 4}, s = {7, 6, 12, 7};
    printf("%d %d\n", inside(r, big), inside(s, big));
    return 0;
}
