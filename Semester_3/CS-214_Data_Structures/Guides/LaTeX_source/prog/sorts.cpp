#include <iostream>
#include <vector>
using namespace std;
typedef vector<int> V;
void bubble(V& a) {
    for (int pass = (int)a.size() - 1; pass > 0; pass--) {
        bool swapped = false;                             // the FLAG
        for (int j = 0; j < pass; j++)
            if (a[j] > a[j+1]) { swap(a[j], a[j+1]); swapped = true; }
        if (!swapped) return;                             // already sorted: stop early
    }
}
void insertion(V& a) {
    for (int i = 1; i < (int)a.size(); i++) {
        int x = a[i], j = i - 1;
        while (j >= 0 && a[j] > x) { a[j+1] = a[j]; j--; }
        a[j+1] = x;
    }
}
void selection(V& a) {
    for (int i = 0; i < (int)a.size() - 1; i++) {
        int m = i;
        for (int j = i + 1; j < (int)a.size(); j++) if (a[j] < a[m]) m = j;
        swap(a[i], a[m]);
    }
}
void shell(V& a) {
    int n = a.size();
    for (int gap = n / 2; gap > 0; gap /= 2)
        for (int i = gap; i < n; i++) {
            int x = a[i], j = i;
            while (j >= gap && a[j-gap] > x) { a[j] = a[j-gap]; j -= gap; }
            a[j] = x;
        }
}
void mergeSort(V& a, int lo, int hi) {
    if (lo >= hi) return;
    int mid = (lo + hi) / 2;
    mergeSort(a, lo, mid); mergeSort(a, mid + 1, hi);
    V t; int i = lo, j = mid + 1;
    while (i <= mid && j <= hi) t.push_back(a[i] <= a[j] ? a[i++] : a[j++]);
    while (i <= mid) t.push_back(a[i++]);
    while (j <= hi)  t.push_back(a[j++]);
    for (int k = 0; k < (int)t.size(); k++) a[lo + k] = t[k];
}
int partition(V& a, int lo, int hi) {                     // last element is the pivot
    int p = a[hi], i = lo - 1;
    for (int j = lo; j < hi; j++) if (a[j] <= p) swap(a[++i], a[j]);
    swap(a[i+1], a[hi]); return i + 1;
}
void quickSort(V& a, int lo, int hi) {
    if (lo < hi) { int p = partition(a, lo, hi); quickSort(a, lo, p - 1); quickSort(a, p + 1, hi); }
}
void siftDown(V& a, int i, int n) {                       // max-heap
    while (2 * i + 1 < n) {
        int c = 2 * i + 1;
        if (c + 1 < n && a[c+1] > a[c]) c++;              // the bigger child
        if (a[i] >= a[c]) return;
        swap(a[i], a[c]); i = c;
    }
}
void heapSort(V& a) {
    int n = a.size();
    for (int i = n / 2 - 1; i >= 0; i--) siftDown(a, i, n);         // build
    for (int last = n - 1; last > 0; last--) { swap(a[0], a[last]); siftDown(a, 0, last); }
}
void show(const char* s, V& a) { cout << s; for (int x : a) cout << x << " "; cout << endl; }
int main() {
    V d = {7, 1, 2, 9, 5, 4, 8, 3, 6}, a;
    a = d; bubble(a);                  show("bubble    ", a);
    a = d; insertion(a);               show("insertion ", a);
    a = d; selection(a);               show("selection ", a);
    a = d; shell(a);                   show("shell     ", a);
    a = d; mergeSort(a, 0, a.size()-1); show("merge     ", a);
    a = d; quickSort(a, 0, a.size()-1); show("quick     ", a);
    a = d; heapSort(a);                show("heap      ", a);
}
