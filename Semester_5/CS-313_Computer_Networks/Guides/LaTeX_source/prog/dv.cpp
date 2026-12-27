#include <iostream>
#include <vector>
#include <string>
using namespace std;
const int INF = 999, N = 5;
const string name = "ABCDE";

int main() {                       // graph of CS-324, May 2022, Q3(a)
    int c[N][N] = {{  0,  18,  21,  12, INF},
                   { 18,   0, INF,   5,  11},
                   { 21, INF,   0,  15, INF},
                   { 12,   5,  15,   0,  17},
                   {INF,  11, INF,  17,   0}};
    vector<vector<int>> D(N, vector<int>(N)), hop(N, vector<int>(N));
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) { D[i][j] = c[i][j]; hop[i][j] = j; }
    bool change = true;
    for (int round = 1; change; round++) {
        vector<vector<int>> old = D;           // tables sent by the neighbours
        change = false;
        for (int i = 0; i < N; i++)
            for (int k = 0; k < N; k++)
                if (k != i && c[i][k] < INF)   // k is a neighbour of i
                    for (int j = 0; j < N; j++)
                        if (c[i][k] + old[k][j] < D[i][j]) {
                            D[i][j] = c[i][k] + old[k][j]; hop[i][j] = k; change = true;
                        }
        cout << "after exchange " << round << (change ? "" : " (no change, stop)") << "\n";
        if (change) for (int i : {2, 4}) {
            cout << "  " << name[i] << ":";
            for (int j = 0; j < N; j++) if (j != i) cout << "  " << name[j] << "=" << D[i][j] << " via " << name[hop[i][j]];
            cout << "\n";
        }
    }
}
