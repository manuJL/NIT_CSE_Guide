#include <iostream>
using namespace std;
int sum(int n = 10) { return n <= 0 ? 0 : n + sum(n - 1); }      // default argument
void merge(const int* a, int n, const int* b, int m, int* c) {   // one from A, one from B, ...
    const int *ea = a + n, *eb = b + m;
    while (a < ea || b < eb) {
        if (a < ea) *c++ = *a++;
        if (b < eb) *c++ = *b++;
    }
}
int main() {
    cout << sum(4) << " " << sum() << endl;
    int A[] = {2, 4, 8, 32, 16, 60, 70, 89, 98}, B[] = {3, 7, 9, 30, 35, 24}, C[15];
    merge(A, 9, B, 6, C);
    for (int* p = C; p < C + 15; p++) cout << *p << " ";
    cout << endl;
}
