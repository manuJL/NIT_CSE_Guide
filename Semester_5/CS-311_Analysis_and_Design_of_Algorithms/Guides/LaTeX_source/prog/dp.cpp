#include <iostream>
#include <string>
#include <vector>
#include <climits>
using namespace std;

string paren(vector<vector<int>> &s, int i, int j) {
    if (i == j) return "A" + to_string(i);
    return "(" + paren(s, i, s[i][j]) + paren(s, s[i][j] + 1, j) + ")";
}
void matrixChain(vector<int> d) {               // matrix Ai is d[i-1] x d[i]
    int n = d.size() - 1;
    vector<vector<int>> m(n + 1, vector<int>(n + 1, 0)), s = m;
    for (int len = 2; len <= n; len++)
        for (int i = 1, j = len; j <= n; i++, j++) {
            m[i][j] = INT_MAX;
            for (int k = i; k < j; k++) {
                int c = m[i][k] + m[k + 1][j] + d[i - 1] * d[k] * d[j];
                if (c < m[i][j]) { m[i][j] = c; s[i][j] = k; }
            }
        }
    cout << m[1][n] << "  " << paren(s, 1, n) << "\n";
}
void lcs(string x, string y) {
    int m = x.size(), n = y.size();
    vector<vector<int>> c(m + 1, vector<int>(n + 1, 0));
    for (int i = 1; i <= m; i++)
        for (int j = 1; j <= n; j++)
            c[i][j] = x[i-1] == y[j-1] ? c[i-1][j-1] + 1 : max(c[i-1][j], c[i][j-1]);
    string z;
    for (int i = m, j = n; i && j; )
        if (x[i-1] == y[j-1]) { z = x[i-1] + z; i--; j--; }
        else if (c[i-1][j] >= c[i][j-1]) i--; else j--;
    cout << c[m][n] << "  " << z << "\n";
}
void knapsack(vector<int> p, vector<int> w, int M) {
    int n = p.size();
    vector<vector<int>> f(n + 1, vector<int>(M + 1, 0));
    for (int i = 1; i <= n; i++)
        for (int c = 0; c <= M; c++) {
            f[i][c] = f[i-1][c];
            if (w[i-1] <= c) f[i][c] = max(f[i][c], f[i-1][c - w[i-1]] + p[i-1]);
        }
    cout << f[n][M] << "  items:";
    for (int i = n, c = M; i > 0; i--)
        if (f[i][c] != f[i-1][c]) { cout << " " << i; c -= w[i-1]; }
    cout << "\n";
}
int main() {
    matrixChain({2, 5, 4, 2, 4});               // CS-311, Nov 2022
    matrixChain({30, 35, 15, 5, 10, 20});       // CS-312 supplementary, Dec 2014
    lcs("ACDABA", "BACCDB");                    // CS-311, Nov 2022
    knapsack({2, 5, 8, 1}, {10, 15, 6, 9}, 30); // CSD-312, Nov 2019
    knapsack({11, 21, 31, 33}, {2, 11, 22, 15}, 40); // CS-312 supplementary, 2014
}
