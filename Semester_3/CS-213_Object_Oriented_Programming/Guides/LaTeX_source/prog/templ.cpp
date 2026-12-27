#include <iostream>
#include <string>
using namespace std;
template <class T> T cube(T x) { return x * x * x; }                     // function template
template <class T> void sortDown(T a[], int n) {                         // generic sort, falling order
    for (int i = 0; i < n - 1; i++)
        for (int j = i + 1; j < n; j++)
            if (a[j] > a[i]) { T t = a[i]; a[i] = a[j]; a[j] = t; }
}
template <class T> class Pair {                                          // class template
    T a, b;
public:
    Pair(T x, T y) : a(x), b(y) {}
    T Add() { return a + b; }
};
int main() {
    cout << cube(3) << " " << cube(1.5f) << " " << cube(2.1) << endl;
    int v[] = {4, 9, 1, 7}; sortDown(v, 4);
    for (int x : v) cout << x << " ";
    string s[] = {"pen", "bag", "tea"}; sortDown(s, 3);
    for (string x : s) cout << x << " ";
    cout << endl << Pair<int>(3, 4).Add() << " " << Pair<string>("NIT ", "Hamirpur").Add() << endl;
}
