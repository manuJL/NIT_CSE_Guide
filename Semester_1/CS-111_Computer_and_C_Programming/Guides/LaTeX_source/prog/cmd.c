#include <stdio.h>
#include <stdlib.h>
int main(int argc, char *argv[])
{
    int i, sum = 0;
    printf("argc = %d\n", argc);
    for (i = 1; i < argc; i++)      /* argv[0] is the program name */
        sum += atoi(argv[i]);       /* text to integer */
    printf("sum = %d\n", sum);
    return 0;
}
