#include <cstdio>
int fun(int n) {
    int x = 1, k;
    if (n == 1) return x;
    for (k = 1; k < n; ++k)
        x = x + fun(k) * fun(n - k);
    return x;
}
int main() { for (int i = 1; i <= 5; i++) printf("fun(%d) = %d\n", i, fun(i)); }
