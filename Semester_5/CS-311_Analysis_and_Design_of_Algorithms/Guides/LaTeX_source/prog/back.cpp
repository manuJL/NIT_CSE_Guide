#include <iostream>
#include <cstdlib>
#include <vector>
using namespace std;
int x[20], solutions, nodes;

bool safe(int k, int col) {                     // can queen k stand in this column?
    for (int j = 1; j < k; j++)
        if (x[j] == col || abs(x[j] - col) == k - j) return false;
    return true;
}
void queens(int k, int n) {
    for (int c = 1; c <= n; c++)
        if (safe(k, c)) {
            x[k] = c;
            if (k == n) {
                if (++solutions <= 2) { for (int i = 1; i <= n; i++) cout << x[i] << " "; cout << "\n"; }
            } else queens(k + 1, n);
        }
}
vector<int> w; int m;
void subsets(int k, int s, int rest) {          // weights sorted; s = sum so far
    nodes++;                                    // rest = w[k] + w[k+1] + ...
    int n = w.size();
    if (s + w[k] == m) {                        // taking w[k] gives a solution
        for (int i = 0; i < k; i++) if (x[i]) cout << w[i] << " ";
        cout << w[k] << "\n";
    } else if (k + 1 < n && s + w[k] + w[k+1] <= m) {
        x[k] = 1; subsets(k + 1, s + w[k], rest - w[k]);
    }
    if (k + 1 < n && s + rest - w[k] >= m && s + w[k+1] <= m) {
        x[k] = 0; subsets(k + 1, s, rest - w[k]);
    }
}
int main() {
    for (int n : {4, 5, 8}) {
        solutions = 0; cout << "queens " << n << "\n"; queens(1, n);
        cout << "number of solutions: " << solutions << "\n";
    }
    w = {5, 10, 12, 13, 15, 18}; m = 30;        // CS-311 (Section B), 2023, sorted
    cout << "subsets with sum 30\n"; subsets(0, 0, 73);
    cout << "nodes made: " << nodes << "\n";
}
