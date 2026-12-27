#include <iostream>
using namespace std;
// A[i] = average of X[0..i], done in two ways; "work" counts the additions
int main() {
    const int n = 8;
    int X[n] = {4, 8, 6, 2, 10, 12, 0, 6};
    int work1 = 0, work2 = 0;
    double A[n], B[n];
    for (int i = 0; i < n; i++) {          // Method 1: add again from the start
        double sum = 0;
        for (int j = 0; j <= i; j++) { sum += X[j]; work1++; }
        A[i] = sum / (i + 1);
    }
    double run = 0;
    for (int i = 0; i < n; i++) {          // Method 2: keep a running sum
        run += X[i]; work2++;
        B[i] = run / (i + 1);
    }
    cout << "last average: " << A[n-1] << " and " << B[n-1] << endl;
    cout << "additions: method 1 = " << work1 << ", method 2 = " << work2 << endl;
}
