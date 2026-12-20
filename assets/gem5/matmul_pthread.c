/* matmul_pthread.c - multiply two n x n matrices with t threads
 * usage: ./matmul_pthread <n> <t>                              */
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>

static int n, t;
static double *a, *b, *c;

static void *worker(void *arg)
{
    long id = (long)arg;
    for (int i = id; i < n; i += t)          /* each thread takes every t-th row */
        for (int k = 0; k < n; k++)
            for (int j = 0; j < n; j++)
                c[i * n + j] += a[i * n + k] * b[k * n + j];
    return NULL;
}

int main(int argc, char *argv[])
{
    n = (argc > 1) ? atoi(argv[1]) : 16;
    t = (argc > 2) ? atoi(argv[2]) : 4;
    a = malloc(sizeof(double) * n * n);
    b = malloc(sizeof(double) * n * n);
    c = calloc((size_t)n * n, sizeof(double));
    if (!a || !b || !c) { fprintf(stderr, "out of memory\n"); return 1; }
    for (int i = 0; i < n * n; i++) { a[i] = i % 7; b[i] = i % 5; }

    pthread_t th[t];
    for (long i = 0; i < t; i++) pthread_create(&th[i], NULL, worker, (void *)i);
    for (int i = 0; i < t; i++) pthread_join(th[i], NULL);

    double sum = 0.0;
    for (int i = 0; i < n * n; i++) sum += c[i];
    printf("matmul n=%d threads=%d checksum=%.0f\n", n, t, sum);
    return 0;
}
