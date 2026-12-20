/* matmul.c - multiply two n x n matrices (single-threaded)
 * usage: ./matmul <n>                                          */
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[])
{
    int n = (argc > 1) ? atoi(argv[1]) : 16;
    double *a = malloc(sizeof(double) * n * n);
    double *b = malloc(sizeof(double) * n * n);
    double *c = malloc(sizeof(double) * n * n);
    if (!a || !b || !c) { fprintf(stderr, "out of memory\n"); return 1; }

    for (int i = 0; i < n * n; i++) { a[i] = i % 7; b[i] = i % 5; c[i] = 0.0; }

    for (int i = 0; i < n; i++)
        for (int k = 0; k < n; k++)
            for (int j = 0; j < n; j++)
                c[i * n + j] += a[i * n + k] * b[k * n + j];

    double sum = 0.0;
    for (int i = 0; i < n * n; i++) sum += c[i];
    printf("matmul n=%d checksum=%.0f\n", n, sum);

    free(a); free(b); free(c);
    return 0;
}
