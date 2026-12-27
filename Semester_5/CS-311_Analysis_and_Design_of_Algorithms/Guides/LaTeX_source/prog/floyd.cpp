#include <iostream>
#include <iomanip>
using namespace std;
const int INF = 99999;
int main() {                    // CS-312/352 supplementary, Dec 2014, Q5
    int d[4][4] = {{0, 5, 1, INF}, {9, 0, 6, 4}, {INF, 2, 0, 8}, {3, INF, INF, 0}};
    for (int k = 0; k < 4; k++)             // k = vertex now allowed in the middle
        for (int i = 0; i < 4; i++)
            for (int j = 0; j < 4; j++)
                if (d[i][k] + d[k][j] < d[i][j]) d[i][j] = d[i][k] + d[k][j];
    for (auto &row : d) { for (int v : row) cout << setw(4) << v; cout << "\n"; }
}
