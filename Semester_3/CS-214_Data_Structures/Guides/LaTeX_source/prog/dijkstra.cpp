#include <iostream>
#include <string>
using namespace std;
const int n = 6, INF = 1000000;
// 0=S 1=a 2=b 3=c 4=d 5=e ; 0 means "no edge"
int w[n][n] = { {0,1,5,0,0,0}, {0,0,2,2,1,0}, {0,0,0,0,2,0},
                {0,0,0,0,3,1}, {0,0,0,0,0,2}, {0,0,0,0,0,0} };
int main() {
    int dist[n], parent[n]; bool done[n];
    for (int i = 0; i < n; i++) { dist[i] = INF; parent[i] = -1; done[i] = false; }
    dist[0] = 0;
    for (int step = 0; step < n; step++) {
        int u = -1;
        for (int i = 0; i < n; i++)                       // nearest vertex not yet final
            if (!done[i] && (u == -1 || dist[i] < dist[u])) u = i;
        done[u] = true;
        for (int v = 0; v < n; v++)                       // relax every edge out of u
            if (w[u][v] && dist[u] + w[u][v] < dist[v]) { dist[v] = dist[u] + w[u][v]; parent[v] = u; }
    }
    const char* name = "Sabcde";
    for (int i = 0; i < n; i++) 
        cout << name[i] << ": " << dist[i] << (parent[i] >= 0 ? string("  reached from ") + name[parent[i]] : "") << endl;
}
