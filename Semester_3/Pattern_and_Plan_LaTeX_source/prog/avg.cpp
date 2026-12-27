#include <chrono>
#include <iostream>
#include <vector>
using namespace std;

vector<double> slow(const vector<double>& x) {        // O(n^2)
    vector<double> a(x.size());
    for (size_t i = 0; i < x.size(); i++) {
        double sum = 0;
        for (size_t j = 0; j <= i; j++) sum += x[j];  // adds everything again
        a[i] = sum / (i + 1);
    }
    return a;
}

vector<double> fast(const vector<double>& x) {        // O(n)
    vector<double> a(x.size());
    double sum = 0;
    for (size_t i = 0; i < x.size(); i++) { sum += x[i]; a[i] = sum / (i + 1); }
    return a;
}

int main() {
    for (double v : fast({4, 8, 6, 2})) cout << v << " ";
    cout << "\n";
    for (int n : {5000, 10000, 20000}) {
        vector<double> x(n, 1.5);
        auto t0 = chrono::steady_clock::now();
        volatile double k1 = slow(x).back();
        auto t1 = chrono::steady_clock::now();
        volatile double k2 = fast(x).back();
        auto t2 = chrono::steady_clock::now();
        (void)k1; (void)k2;
        cout << n << ": slow " << chrono::duration<double, milli>(t1 - t0).count()
             << " ms, fast " << chrono::duration<double, milli>(t2 - t1).count() << " ms\n";
    }
}
