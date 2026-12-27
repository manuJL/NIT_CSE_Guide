#include <stdio.h>
#include <stdlib.h>
#define SIZE 100
/* put the first string behind the second */
void append(char *first, char *second)
{
    int i = 0, j = 0;
    while (second[i] != '\0')       /* find the end of second */
        i++;
    while (first[j] != '\0')        /* copy first behind it */
        second[i++] = first[j++];
    second[i] = '\0';               /* close the string */
}
int main(void)
{
    char *s1 = malloc(SIZE);
    char *s2 = malloc(2 * SIZE);    /* room for both */
    if (s1 == NULL || s2 == NULL) return 1;
    scanf("%99s %99s", s1, s2);
    append(s1, s2);
    printf("%s\n", s2);
    free(s1);
    free(s2);
    return 0;
}
