#include <stdio.h>
int main(void)
{
    FILE *fp;
    char name[30];
    int n, i;
    float marks;
    fp = fopen("student.txt", "a"); /* "a": add at the end */
    if (fp == NULL) {
        printf("Cannot open the file\n");
        return 1;
    }
    printf("How many students? ");
    scanf("%d", &n);
    for (i = 0; i < n; i++) {
        scanf("%29s %f", name, &marks);
        fprintf(fp, "%s %.1f\n", name, marks);
    }
    fclose(fp);

    fp = fopen("student.txt", "r"); /* read it back to check */
    printf("\nThe file now holds:\n");
    while (fscanf(fp, "%29s %f", name, &marks) == 2)
        printf("%s %.1f\n", name, marks);
    fclose(fp);
    return 0;
}
