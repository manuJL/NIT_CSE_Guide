#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <sys/wait.h>
int main(void) {
    int p[2];                    /* p[0] = read end, p[1] = write end */
    char buf[40];
    pipe(p);
    if (fork() == 0) {           /* child: the writer */
        close(p[0]);
        write(p[1], "hello from child", 17);
        return 0;
    }
    close(p[1]);                 /* parent: the reader */
    read(p[0], buf, sizeof buf); /* waits until data arrives */
    printf("parent received: %s\n", buf);
    wait(NULL);
    return 0;
}
