#include <iostream>
#include <algorithm>
#include <vector>
using namespace std;
int parent_[10], size_[10];

int find(int x) {                       // find with path compression
    if (parent_[x] != x) parent_[x] = find(parent_[x]);
    return parent_[x];
}
bool unite(int a, int b) {              // weighted union (by size)
    a = find(a); b = find(b);
    if (a == b) return false;           // same set: the edge would make a cycle
    if (size_[a] < size_[b]) swap(a, b);
    parent_[b] = a; size_[a] += size_[b];
    return true;
}
struct Edge { int w; char u, v; };

int main() {                            // graph of question 7(b), CS-604, May 2018
    vector<Edge> e = {{9,'A','B'},{3,'A','C'},{10,'B','C'},{6,'A','E'},
                      {4,'B','E'},{6,'C','D'},{5,'D','E'}};
    for (int i = 0; i < 5; i++) { parent_[i] = i; size_[i] = 1; }
    sort(e.begin(), e.end(), [](Edge a, Edge b) { return a.w < b.w; });
    int total = 0;
    for (Edge x : e)
        if (unite(x.u - 'A', x.v - 'A')) {
            total += x.w;
            cout << "take   " << x.u << "-" << x.v << "  " << x.w << "\n";
        } else cout << "reject " << x.u << "-" << x.v << "  " << x.w << "\n";
    cout << "weight " << total << "\n";
}
