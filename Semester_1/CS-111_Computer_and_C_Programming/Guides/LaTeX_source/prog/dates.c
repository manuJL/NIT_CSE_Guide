#include <stdio.h>
struct date { int d, m, y; };
/* negative: a earlier, 0: equal, positive: a later */
int compare(struct date a, struct date b)
{
    if (a.y != b.y) return a.y - b.y;
    if (a.m != b.m) return a.m - b.m;
    return a.d - b.d;
}
int main(void)
{
    struct date a, b;
    int r;
    scanf("%d/%d/%d", &a.d, &a.m, &a.y);
    scanf("%d/%d/%d", &b.d, &b.m, &b.y);
    r = compare(a, b);
    printf("Date %d/%d/%d is %s date %d/%d/%d\n", a.d, a.m, a.y,
           r < 0 ? "earlier than" : r > 0 ? "later than" : "equal to",
           b.d, b.m, b.y);
    return 0;
}
