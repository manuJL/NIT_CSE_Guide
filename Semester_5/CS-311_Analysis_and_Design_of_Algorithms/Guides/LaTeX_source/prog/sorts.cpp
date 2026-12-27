#include <iostream>
#include <vector>
using namespace std;
typedef vector<int> V;

int partition(V &a, int p, int r) {     // last element is the pivot
    int x = a[r], i = p - 1;
    for (int j = p; j < r; j++)
        if (a[j] <= x) swap(a[++i], a[j]);
    swap(a[i + 1], a[r]);
    return i + 1;                       // final place of the pivot
}
void quickSort(V &a, int p, int r) {
    if (p >= r) return;
    int q = partition(a, p, r);
    quickSort(a, p, q - 1);
    quickSort(a, q + 1, r);
}
void merge(V &a, int p, int q, int r) { // no sentinels
    V L(a.begin() + p, a.begin() + q + 1), R(a.begin() + q + 1, a.begin() + r + 1);
    size_t i = 0, j = 0; int k = p;
    while (i < L.size() && j < R.size())
        a[k++] = (L[i] <= R[j]) ? L[i++] : R[j++];   // <= keeps it stable
    while (i < L.size()) a[k++] = L[i++];            // copy what is left
    while (j < R.size()) a[k++] = R[j++];
}
void mergeSort(V &a, int p, int r) {
    if (p >= r) return;
    int q = (p + r) / 2;
    mergeSort(a, p, q); mergeSort(a, q + 1, r);
    merge(a, p, q, r);
}
void siftDown(V &a, int i, int n) {     // max-heapify, children at 2i+1, 2i+2
    while (2 * i + 1 < n) {
        int c = 2 * i + 1;
        if (c + 1 < n && a[c + 1] > a[c]) c++;
        if (a[i] >= a[c]) return;
        swap(a[i], a[c]); i = c;
    }
}
void heapSort(V &a) {
    int n = a.size();
    for (int i = n / 2 - 1; i >= 0; i--) siftDown(a, i, n);           // build: O(n)
    for (int m = n - 1; m > 0; m--) { swap(a[0], a[m]); siftDown(a, 0, m); }
}
void show(const char *s, V a) { cout << s; for (int x : a) cout << x << " "; cout << "\n"; }

int main() {
    V a = {22, 55, 33, 11, 99, 77, 55, 66, 54, 21, 32}, b = a, c = a;
    quickSort(a, 0, a.size() - 1); show("quick: ", a);
    mergeSort(b, 0, b.size() - 1); show("merge: ", b);
    heapSort(c);                   show("heap:  ", c);
}
