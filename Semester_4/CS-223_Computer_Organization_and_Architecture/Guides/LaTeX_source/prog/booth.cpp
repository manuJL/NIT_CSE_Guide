#include <iostream>
#include <bitset>
using namespace std;
int main() {
    const int n = 5;                       // number of bits
    const int mask = (1 << n) - 1;
    int M = -9, multiplier = -13;
    int A = 0, Q = multiplier & mask, q1 = 0;
    for (int i = 0; i < n; i++) {
        int q0 = Q & 1;
        if (q0 == 1 && q1 == 0) A = (A - M) & mask;   // start of a run of 1s
        if (q0 == 0 && q1 == 1) A = (A + M) & mask;   // end of a run of 1s
        q1 = q0;                                      // arithmetic shift right
        Q  = (Q >> 1) | ((A & 1) << (n - 1));
        A  = (A >> 1) | (A & (1 << (n - 1)));         // keep the sign bit
        cout << i + 1 << ":  A=" << bitset<n>(A) << "  Q=" << bitset<n>(Q)
             << "  Q-1=" << q1 << "\n";
    }
    int product = (A << n) | Q;
    if (product >> (2 * n - 1)) product -= 1 << (2 * n);
    cout << "product = " << product << "\n";
}
