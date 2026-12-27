#include <iostream>
#include <vector>
using namespace std;
// 0-1-2 triangle, 1-3 bridge, 3-4-5 triangle
vector<vector<int>> adj = { {1,2}, {0,2,3}, {0,1}, {1,4,5}, {3,5}, {3,4} };
int num[6], low[6], timer = 0; bool cut[6];
void dfs(int u, int parent) {
    num[u] = low[u] = ++timer; int kids = 0;
    for (int v : adj[u]) {
        if (v == parent) continue;
        if (num[v]) low[u] = min(low[u], num[v]);          // back edge
        else {
            dfs(v, u); kids++;
            low[u] = min(low[u], low[v]);
            if (parent != -1 && low[v] >= num[u]) cut[u] = true;
        }
    }
    if (parent == -1 && kids > 1) cut[u] = true;           // special rule for the root
}
int main() {
    dfs(0, -1);
    for (int i = 0; i < 6; i++) cout << i << ": num=" << num[i] << " low=" << low[i]
                                     << (cut[i] ? "  articulation point" : "") << endl;
}
