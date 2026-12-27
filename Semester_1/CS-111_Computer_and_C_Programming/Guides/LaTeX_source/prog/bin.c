#include <stdio.h>
struct point { int x, y; };
int main(void)
{
    struct point p[2] = {{1, 2}, {30000, 4}}, q;
    FILE *fp = fopen("points.dat", "wb");
    if (fp == NULL) return 1;
    fwrite(p, sizeof(struct point), 2, fp);
    fclose(fp);
    fp = fopen("points.dat", "rb");
    fseek(fp, sizeof(struct point), SEEK_SET);  /* jump to record 1 */
    while (fread(&q, sizeof q, 1, fp) == 1)
        printf("%d %d\n", q.x, q.y);
    printf("end of file reached: %s\n", feof(fp) ? "yes" : "no");
    printf("the file has %ld bytes\n", ftell(fp));
    fclose(fp);
    return 0;
}
