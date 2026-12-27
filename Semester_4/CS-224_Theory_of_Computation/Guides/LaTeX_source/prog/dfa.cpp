#include <iostream>
#include <string>
using namespace std;
int main() {
    // next[state][bit]: the state is the remainder of the number divided by 3
    int next[3][2] = {{0, 1}, {2, 0}, {1, 2}};
    for (string w : {"110", "111", "1001", "1010"}) {
        int q = 0;
        cout << w << ": r" << q;
        for (char c : w) { q = next[q][c - '0']; cout << " -> r" << q; }
        cout << (q == 0 ? "   accept" : "   reject") << "\n";
    }
}
