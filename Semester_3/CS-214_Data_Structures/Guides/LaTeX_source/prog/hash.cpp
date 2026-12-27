#include <iostream>
#include <vector>
using namespace std;
const int M = 10, EMPTY = -1;
void insertKey(int T[], int k, bool quadratic) {
    for (int i = 0; i < M; i++) {
        int pos = (k % M + (quadratic ? i * i : i)) % M;
        if (T[pos] == EMPTY) { T[pos] = k; return; }
    }
    cout << "no place found for " << k << endl;
}
int main() {
    int keys[] = {48, 15, 42, 31, 72, 61, 33, 17, 146};
    for (int q = 0; q <= 1; q++) {
        int T[M]; for (int& x : T) x = EMPTY;
        for (int k : keys) insertKey(T, k, q);
        cout << (q ? "quadratic: " : "linear:    ");
        for (int x : T) { if (x == EMPTY) cout << "- "; else cout << x << " "; }
        cout << endl;
    }
}
