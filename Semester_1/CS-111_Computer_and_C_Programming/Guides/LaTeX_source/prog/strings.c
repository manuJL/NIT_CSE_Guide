#include <stdio.h>
#include <string.h>
int main(void)
{
    char a[20] = "NIT", b[20];
    printf("length %d, size of the array %d\n",
           (int)strlen(a), (int)sizeof(a));
    strcpy(b, a);                   /* b = a is not allowed */
    strcat(b, " Hamirpur");
    printf("%s\n", b);
    printf("%d %d\n", strcmp("cat", "cat") == 0, strcmp("cat", "dog") < 0);
    return 0;
}
