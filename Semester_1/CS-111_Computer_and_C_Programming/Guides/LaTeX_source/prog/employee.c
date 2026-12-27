#include <stdio.h>
#define MAX 50
struct date { int d, m, y; };
struct employee {
    int code;
    char name[30];
    struct date join;               /* a structure inside a structure */
};
int years(struct date j, struct date t)     /* full years of service */
{
    int y = t.y - j.y;
    if (t.m < j.m || (t.m == j.m && t.d < j.d))
        y--;                        /* this year is not complete */
    return y;
}
int main(void)
{
    struct employee e[MAX];
    struct date today;
    int n, i;
    scanf("%d", &n);
    for (i = 0; i < n; i++)
        scanf("%d %29s %d %d %d", &e[i].code, e[i].name,
              &e[i].join.d, &e[i].join.m, &e[i].join.y);
    scanf("%d %d %d", &today.d, &today.m, &today.y);
    printf("Three years or more:\n");
    for (i = 0; i < n; i++)
        if (years(e[i].join, today) >= 3)
            printf("%d %s\n", e[i].code, e[i].name);
    return 0;
}
