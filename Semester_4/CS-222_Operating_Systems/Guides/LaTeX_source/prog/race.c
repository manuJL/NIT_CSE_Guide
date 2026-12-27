#include <stdio.h>
#include <pthread.h>
#include <semaphore.h>
#define N 1000000
long unsafe = 0, safe = 0;
sem_t mutex;
void *work(void *x) {
    for (int i = 0; i < N; i++) {
        unsafe++;                 /* no protection */
        sem_wait(&mutex);         /* wait (P)      */
        safe++;                   /* critical section */
        sem_post(&mutex);         /* signal (V)    */
    }
    return NULL;
}
int main(void) {
    pthread_t a, b;
    sem_init(&mutex, 0, 1);       /* start value 1 = free */
    pthread_create(&a, NULL, work, NULL);
    pthread_create(&b, NULL, work, NULL);
    pthread_join(a, NULL); pthread_join(b, NULL);
    printf("expected        : %d\n", 2 * N);
    printf("without lock    : %ld%s\n", unsafe, unsafe < 2 * N ? "  (updates were lost)" : "");
    printf("with semaphore  : %ld\n", safe);
    return 0;
}
