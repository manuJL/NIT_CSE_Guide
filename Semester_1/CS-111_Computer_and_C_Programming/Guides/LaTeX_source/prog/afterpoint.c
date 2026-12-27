#include <stdio.h>
int main(void)
{
    char s[50];
    int i = 0, count = 0;
    printf("Number: ");
    scanf("%49s", s);               /* read it as text */
    while (s[i] != '\0' && s[i] != '.')
        i++;                        /* go to the point */
    if (s[i] == '.') {
        i++;
        while (s[i] >= '0' && s[i] <= '9') {
            count++;
            i++;
        }
    }
    printf("Digits after the point = %d\n", count);
    return 0;
}
