#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
struct Edge { int u, v, w; };
int parent[10];
int findRoot(int x) { while (parent[x] != x) x = parent[x]; return x; }   // which group?
int main() {
    vector<Edge> e = { {0,1,4},{0,7,8},{1,2,8},{1,7,11},{2,3,7},{2,8,2},{2,5,4},
                       {3,4,9},{3,5,14},{4,5,10},{5,6,2},{6,7,1},{6,8,6},{7,8,7} };
    sort(e.begin(), e.end(), [](Edge a, Edge b) { return a.w < b.w; });
    for (int i = 0; i < 9; i++) parent[i] = i;          // each vertex is its own group
    int total = 0, used = 0;
    for (Edge x : e) {
        int a = findRoot(x.u), b = findRoot(x.v);
        if (a == b) continue;                           // same group: it would make a cycle
        parent[a] = b; total += x.w; used++;
        cout << x.u << "-" << x.v << " (" << x.w << ")  ";
        if (used == 8) break;                           // n-1 edges are enough
    }
    cout << "\nweight = " << total << endl;
}
