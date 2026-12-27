#include <iostream>
#include <vector>
#include <queue>
using namespace std;
vector<vector<int>> adj = { {1,2}, {0,3}, {0,3}, {1,2,4}, {3} };   // adjacency list
void bfs(int s) {
    vector<bool> seen(adj.size(), false);
    queue<int> q; q.push(s); seen[s] = true;
    while (!q.empty()) {
        int u = q.front(); q.pop(); cout << u << " ";
        for (int v : adj[u]) if (!seen[v]) { seen[v] = true; q.push(v); }
    }
}
vector<bool> seen(5, false);
void dfs(int u) {
    seen[u] = true; cout << u << " ";
    for (int v : adj[u]) if (!seen[v]) dfs(v);
}
int main() { cout << "BFS: "; bfs(0); cout << "\nDFS: "; dfs(0); cout << endl; }
