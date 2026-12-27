#include <iostream>
#include <vector>
#include <queue>
using namespace std;
int main() {
    // a=0 b=1 c=2 d=3 e=4 f=5 g=6 h=7 i=8
    vector<vector<int>> adj = { {1,2,4}, {3,4}, {5,7}, {6}, {6,7,8}, {7}, {8}, {8}, {} };
    vector<int> in(9, 0);
    for (auto& row : adj) for (int v : row) in[v]++;    // count incoming edges
    queue<int> q;
    for (int v = 0; v < 9; v++) if (in[v] == 0) q.push(v);
    int done = 0;
    while (!q.empty()) {
        int u = q.front(); q.pop(); done++;
        cout << char('a' + u) << " ";
        for (int v : adj[u]) if (--in[v] == 0) q.push(v);
    }
    cout << (done == 9 ? "" : "  there is a cycle") << endl;
}
