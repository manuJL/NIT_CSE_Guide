#include <stdio.h>
#include <unistd.h>
#include <pthread.h>
#include <semaphore.h>
sem_t mutex, wrt;            /* both start at 1 */
int readcount = 0, data = 0;
void *writer(void *x) {
    sem_wait(&wrt);
    data = 10; printf("writer wrote %d\n", data);
    sem_post(&wrt);
    return NULL;
}
void *reader(void *x) {
    sem_wait(&mutex);
    if (++readcount == 1) sem_wait(&wrt);   /* first reader locks out writers */
    sem_post(&mutex);
    printf("a reader saw %d\n", data);      /* many readers may be here */
    sem_wait(&mutex);
    if (--readcount == 0) sem_post(&wrt);   /* last reader lets writers in */
    sem_post(&mutex);
    return NULL;
}
int main(void) {
    pthread_t w, r[3];
    sem_init(&mutex, 0, 1); sem_init(&wrt, 0, 1);
    pthread_create(&w, NULL, writer, NULL);
    usleep(20000);                          /* let the writer go first */
    for (int i = 0; i < 3; i++) pthread_create(&r[i], NULL, reader, NULL);
    pthread_join(w, NULL);
    for (int i = 0; i < 3; i++) pthread_join(r[i], NULL);
    return 0;
}
