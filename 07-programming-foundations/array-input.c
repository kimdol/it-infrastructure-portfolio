#include <stdio.h>

enum { SAMPLE_COUNT = 15 };

static void print_samples(const int samples[SAMPLE_COUNT])
{
    for (int i = 0; i < SAMPLE_COUNT; i++) {
        printf("data[%d] = %d\n", i, samples[i]);
    }
}

int main(void)
{
    int samples[SAMPLE_COUNT];

    for (int i = 0; i < SAMPLE_COUNT; i++) {
        if (scanf("%d", &samples[i]) != 1) {
            fprintf(stderr, "Expected %d integers. Invalid input at index %d.\n",
                    SAMPLE_COUNT, i);
            return 1;
        }
    }

    print_samples(samples);
    return 0;
}
