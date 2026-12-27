#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>
int main(void) {
    pid_t child = fork();              /* parent makes a child            */
    if (child == 0) {
        pid_t grand = fork();          /* child makes a grandchild        */
        if (grand == 0) {
            printf("grandchild: I speak first\n");
            return 0;                  /* grandchild ends                 */
        }
        wait(NULL);                    /* child waits for the grandchild  */
        printf("child: I speak second\n");
        return 0;
    }
    wait(NULL);                        /* parent waits for the child      */
    printf("parent: I speak last\n");
    return 0;
}
