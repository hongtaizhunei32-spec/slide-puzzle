// board_c.c
#include <stdlib.h>

#ifdef _WIN32
#define EXPORT __declspec(dllexport)
#else
#define EXPORT
#endif

// dir: 0=up, 1=down, 2=left, 3=right
EXPORT int board_move(int* tiles, int size, int* blank_index, int dir) {
    int b = *blank_index;
    int row = b / size;
    int col = b % size;

    int target = -1;

    if (dir == 0 && row > 0) target = b - size;
    else if (dir == 1 && row < size - 1) target = b + size;
    else if (dir == 2 && col > 0) target = b - 1;
    else if (dir == 3 && col < size - 1) target = b + 1;
    else return 0;

    int tmp = tiles[b];
    tiles[b] = tiles[target];
    tiles[target] = tmp;

    *blank_index = target;
    return 1;
}

EXPORT void board_shuffle(int* tiles, int size, int* blank_index, int steps, unsigned int seed) {
    int n = size * size;

    for (int i = 0; i < n - 1; i++) {
        tiles[i] = i + 1;
    }
    tiles[n - 1] = 0;
    *blank_index = n - 1;

    srand(seed);

    int last = -1;

    for (int i = 0; i < steps; i++) {
        int dirs[4];
        int k = 0;

        int b = *blank_index;
        int row = b / size;
        int col = b % size;

        if (row > 0) dirs[k++] = 0;
        if (row < size - 1) dirs[k++] = 1;
        if (col > 0) dirs[k++] = 2;
        if (col < size - 1) dirs[k++] = 3;

        int opp = -1;
        if (last == 0) opp = 1;
        else if (last == 1) opp = 0;
        else if (last == 2) opp = 3;
        else if (last == 3) opp = 2;

        if (k > 1 && opp != -1) {
            for (int j = 0; j < k; j++) {
                if (dirs[j] == opp) {
                    dirs[j] = dirs[k - 1];
                    k--;
                    break;
                }
            }
        }

        int dir = dirs[rand() % k];
        board_move(tiles, size, blank_index, dir);
        last = dir;
    }
}