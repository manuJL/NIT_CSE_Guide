#include <stdio.h>
#include <pthread.h>
#include <semaphore.h>
#define SIZE 3
int buf[SIZE], in = 0, out = 0;
sem_t empty, full, mutex;
void *producer(void *x) {
    for (int item = 1; item <= 6; item++) {
        sem_wait(&empty);            /* wait for an empty place */
        sem_wait(&mutex);
        buf[in] = item; in = (in + 1) % SIZE;
        sem_post(&mutex);
        sem_post(&full);             /* one more full place */
    }
    return NULL;
}
void *consumer(void *x) {
    int sum = 0;
    for (int k = 1; k <= 6; k++) {
        sem_wait(&full);             /* wait for an item */
        sem_wait(&mutex);
        int item = buf[out]; out = (out + 1) % SIZE;
        sem_post(&mutex);
        sem_post(&empty);
        printf("took %d\n", item); sum += item;
    }
    printf("sum of all items = %d\n", sum);
    return NULL;
}
int main(void) {
    pthread_t p, c;
    sem_init(&empty, 0, SIZE); sem_init(&full, 0, 0); sem_init(&mutex, 0, 1);
    pthread_create(&p, NULL, producer, NULL);
    pthread_create(&c, NULL, consumer, NULL);
    pthread_join(p, NULL); pthread_join(c, NULL);
    return 0;
}
